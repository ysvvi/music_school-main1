import re

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods

from .models import AllowedStudent, AllowedTeacher, StudentProfile, TeacherProfile, User


def _normalize_full_name(value: str) -> str:
    value = (value or "").strip()
    value = re.sub(r"\s+", " ", value)
    return value


def _lower_name(value: str) -> str:
    return _normalize_full_name(value).lower()


def _swap_first_two_words(value: str) -> str:
    parts = _lower_name(value).split()
    if len(parts) < 2:
        return _lower_name(value)
    swapped = [parts[1], parts[0]] + parts[2:]
    return " ".join(swapped)


def _username_candidates_from_input(full_name: str) -> list[str]:
    a = _lower_name(full_name)
    b = _swap_first_two_words(full_name)
    if a == b:
        return [a]
    return [a, b]


def _username_from_allowed_full_name(full_name: str) -> str:
    return _lower_name(full_name)


def _split_name_for_user_fields(full_name: str) -> tuple[str, str]:
    full_name = _normalize_full_name(full_name)
    parts = full_name.split()
    if len(parts) >= 2:
        last_name = parts[0]
        first_name = " ".join(parts[1:])
        return first_name, last_name
    return "", full_name


def _display_name(value: str) -> str:
    parts = _normalize_full_name(value).split()
    return " ".join([p[:1].upper() + p[1:] if p else "" for p in parts]).strip()


def _display_name_from_user(user: User) -> str:
    if (user.last_name or "").strip() or (user.first_name or "").strip():
        return _display_name(" ".join([user.last_name, user.first_name]))
    return _display_name(user.username)


@require_http_methods(["GET", "POST"])
def login_view(request):
    error = None
    if request.method == "POST":
        full_name = _normalize_full_name(request.POST.get("full_name", ""))
        password = request.POST.get("password", "")

        user = None
        for username in _username_candidates_from_input(full_name):
            user = authenticate(request, username=username, password=password)
            if user is not None:
                break
        if user is None:
            error = "Неверные данные для входа."
        else:
            login(request, user)
            return redirect("index")

    return render(request, "users/login.html", {"error": error})


@require_http_methods(["GET", "POST"])
def register_view(request):
    error = None
    allowed_students = AllowedStudent.objects.order_by("full_name").all()
    allowed_teachers = AllowedTeacher.objects.order_by("full_name").all()

    student_specialties = (
        AllowedStudent.objects.exclude(specialty="")
        .values_list("specialty", flat=True)
        .distinct()
        .order_by("specialty")
    )
    student_classes = (
        AllowedStudent.objects.exclude(class_name="")
        .values_list("class_name", flat=True)
        .distinct()
        .order_by("class_name")
    )
    teacher_specialties = (
        AllowedTeacher.objects.exclude(specialty="")
        .values_list("specialty", flat=True)
        .distinct()
        .order_by("specialty")
    )

    if request.method == "POST":
        role = request.POST.get("role", "student")
        password = request.POST.get("password", "")

        if role == "teacher":
            full_name = _normalize_full_name(request.POST.get("teacher_full_name", ""))
            selected_specialty = _normalize_full_name(request.POST.get("teacher_specialty", ""))
            phone = _normalize_full_name(request.POST.get("teacher_phone", ""))
            allowed = (
                AllowedTeacher.objects.filter(full_name__iexact=full_name).first()
                or AllowedTeacher.objects.filter(full_name__iexact=_swap_first_two_words(full_name)).first()
            )
            if not allowed:
                error = "Такого преподавателя нет. Обратитесь в секретарскую школы для регистрации пользователя."
            elif not selected_specialty:
                error = "Выберите специальность."
            elif not phone:
                error = "Введите номер телефона."
            elif allowed.specialty and allowed.specialty != selected_specialty:
                error = "Выберите специальность, соответствующую преподавателю."
            else:
                username = _username_from_allowed_full_name(allowed.full_name)
                if User.objects.filter(username=username).exists():
                    error = "Пользователь уже зарегистрирован. Перейдите во вход."
                else:
                    user = User.objects.create_user(username=username, role="teacher", phone=phone)
                    user.first_name, user.last_name = _split_name_for_user_fields(allowed.full_name)
                    user.set_password(password)
                    user.save()
                    TeacherProfile.objects.create(user=user, specialty=selected_specialty, phone=phone)
                    login(request, user)
                    return redirect("index")
        else:
            full_name = _normalize_full_name(request.POST.get("student_full_name", ""))
            parent_phone = _normalize_full_name(request.POST.get("parent_phone", ""))
            selected_specialty = _normalize_full_name(request.POST.get("student_specialty", ""))
            selected_class = _normalize_full_name(request.POST.get("student_class", ""))
            allowed = (
                AllowedStudent.objects.filter(full_name__iexact=full_name).first()
                or AllowedStudent.objects.filter(full_name__iexact=_swap_first_two_words(full_name)).first()
            )
            if not allowed:
                error = "Такого ученика нет. Обратитесь в секретарскую школы для регистрации пользователя."
            elif not selected_specialty or not selected_class:
                error = "Выберите специальность и класс."
            elif not parent_phone:
                error = "Введите номер телефона."
            elif allowed.specialty and allowed.specialty != selected_specialty:
                error = "Выберите специальность, соответствующую ученику."
            elif allowed.class_name and allowed.class_name != selected_class:
                error = "Выберите класс, соответствующий ученику."
            else:
                username = _username_from_allowed_full_name(allowed.full_name)
                if User.objects.filter(username=username).exists():
                    error = "Пользователь уже зарегистрирован. Перейдите во вход."
                else:
                    user = User.objects.create_user(username=username, role="student", phone=parent_phone)
                    user.first_name, user.last_name = _split_name_for_user_fields(allowed.full_name)
                    user.set_password(password)
                    user.save()
                    StudentProfile.objects.create(
                        user=user,
                        specialty=selected_specialty,
                        class_name=selected_class,
                        parent_phone=parent_phone,
                    )
                    login(request, user)
                    return redirect("index")

    return render(
        request,
        "users/register.html",
        {
            "error": error,
            "allowed_students": allowed_students,
            "allowed_teachers": allowed_teachers,
            "student_specialties": student_specialties,
            "student_classes": student_classes,
            "teacher_specialties": teacher_specialties,
        },
    )


@login_required
def logout_view(request):
    logout(request)
    return redirect("index")


@login_required
def profile_view(request):
    context = {"user_obj": request.user, "display_name": _display_name_from_user(request.user)}
    if request.user.role == "teacher":
        context["teacher_profile"] = getattr(request.user, "teacher_profile", None)
    else:
        context["student_profile"] = getattr(request.user, "student_profile", None)
    return render(request, "users/profile.html", context)
