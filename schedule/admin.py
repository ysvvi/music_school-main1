from django.contrib import admin
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.utils.http import urlencode

from .models import ClassGroup, Specialty, StudentLesson, Teacher, TeacherLesson


@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    search_fields = ("name",)


@admin.register(ClassGroup)
class ClassGroupAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    search_fields = ("full_name",)


@admin.register(StudentLesson)
class StudentLessonAdmin(admin.ModelAdmin):
    list_display = ("specialty", "class_group", "subject", "weekday", "start_time", "end_time", "teacher", "room")
    list_filter = ("weekday", "specialty", "class_group", "subject")
    search_fields = ("teacher__full_name", "room", "class_group__name", "specialty__name", "subject__name")

    def get_changeform_initial_data(self, request):
        initial = super().get_changeform_initial_data(request)
        for field in ("specialty", "class_group"):
            value = request.GET.get(field)
            if value:
                initial[field] = value
        return initial

    def response_add(self, request, obj, post_url_continue=None):
        if "_addanother" in request.POST:
            url = reverse("admin:schedule_studentlesson_add")
            query = urlencode(
                {
                    "specialty": obj.specialty_id,
                    "class_group": obj.class_group_id,
                }
            )
            return HttpResponseRedirect(f"{url}?{query}")
        return super().response_add(request, obj, post_url_continue=post_url_continue)


@admin.register(TeacherLesson)
class TeacherLessonAdmin(admin.ModelAdmin):
    list_display = ("teacher", "specialty", "class_group", "subject", "weekday", "start_time", "end_time", "class_level", "room")
    list_filter = ("weekday", "teacher", "specialty", "class_group", "subject", "class_level")
    search_fields = ("teacher__full_name", "room", "specialty__name", "class_group__name", "subject__name")
