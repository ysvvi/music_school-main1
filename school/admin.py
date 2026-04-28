from django.contrib import admin

from .models import AttestationDocument, Subject, Teacher


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    search_fields = ('name',)


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'work_experience_years')
    search_fields = ('full_name',)
    filter_horizontal = ('subjects',)


@admin.register(AttestationDocument)
class AttestationDocumentAdmin(admin.ModelAdmin):
    list_display = ('title', 'uploaded_at')
