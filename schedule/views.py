from django.shortcuts import render

from .models import ClassGroup, Specialty, StudentLesson, Teacher, TeacherLesson, Weekday


def student_schedule(request):
    specialties = Specialty.objects.order_by("name").all()
    classes = ClassGroup.objects.order_by("name").all()
    weekdays = Weekday.choices

    specialty_id = request.GET.get("specialty") or ""
    class_id = request.GET.get("class_group") or ""
    weekday = request.GET.get("weekday") or ""

    lessons = []
    message = None

    if specialty_id and class_id and weekday:
        lessons = list(
            StudentLesson.objects.select_related("teacher", "class_group", "specialty", "subject")
            .filter(specialty_id=specialty_id, class_group_id=class_id, weekday=weekday)
            .order_by("start_time")
        )
        if not lessons:
            message = "У указанного класса нет занятий на выбранный день."

    return render(
        request,
        "schedule/student_schedule.html",
        {
            "specialties": specialties,
            "classes": classes,
            "weekdays": weekdays,
            "selected_specialty": specialty_id,
            "selected_class": class_id,
            "selected_weekday": weekday,
            "lessons": lessons,
            "message": message,
        },
    )


def teacher_schedule(request):
    teachers = Teacher.objects.order_by("full_name").all()
    weekdays = Weekday.choices

    teacher_id = request.GET.get("teacher") or ""
    weekday = request.GET.get("weekday") or ""

    lessons = []
    message = None

    if teacher_id and weekday:
        lessons = list(
            TeacherLesson.objects.select_related("teacher", "specialty", "class_group", "subject")
            .filter(teacher_id=teacher_id, weekday=weekday)
            .order_by("start_time")
        )
        if not lessons:
            message = "У преподавателя нет занятий на выбранный день."

    return render(
        request,
        "schedule/teacher_schedule.html",
        {
            "teachers": teachers,
            "weekdays": weekdays,
            "selected_teacher": teacher_id,
            "selected_weekday": weekday,
            "lessons": lessons,
            "message": message,
        },
    )
