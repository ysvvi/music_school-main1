from django.contrib import admin

from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin

from .models import AllowedStudent, AllowedTeacher, StudentProfile, TeacherProfile, User


@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Персональные данные', {'fields': ('first_name', 'last_name', 'email', 'phone')}),
        ('Права доступа', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Важные даты', {'fields': ('last_login', 'date_joined')}),
        ('Роль', {'fields': ('role',)}),
    )
    add_fieldsets = (
        (None, {'classes': ('wide',), 'fields': ('username', 'password1', 'password2')}),
    )
    list_display = ('username', 'first_name', 'last_name', 'role', 'is_staff')
    list_filter = ('role', 'is_staff', 'is_superuser', 'is_active')
    search_fields = ('username', 'first_name', 'last_name')


@admin.register(AllowedStudent)
class AllowedStudentAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'specialty', 'class_name')
    search_fields = ('full_name', 'specialty', 'class_name')


@admin.register(AllowedTeacher)
class AllowedTeacherAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'specialty')
    search_fields = ('full_name', 'specialty')


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'specialty', 'class_name', 'parent_phone')
    search_fields = ('user__username', 'user__first_name', 'user__last_name')


@admin.register(TeacherProfile)
class TeacherProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'specialty', 'phone')
    search_fields = ('user__username', 'user__first_name', 'user__last_name')
