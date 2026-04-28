from django.contrib import admin

from .models import CallRequest, TrialLessonRequest


@admin.register(CallRequest)
class CallRequestAdmin(admin.ModelAdmin):
    list_display = ("phone", "created_at")
    search_fields = ("phone",)
    ordering = ("-created_at",)


@admin.register(TrialLessonRequest)
class TrialLessonRequestAdmin(admin.ModelAdmin):
    list_display = ("parent_name", "phone", "child_age", "created_at")
    search_fields = ("parent_name", "phone")
    list_filter = ("child_age",)
    ordering = ("-created_at",)
