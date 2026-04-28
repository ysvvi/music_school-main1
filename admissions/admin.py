from django.contrib import admin

from .models import Department, Direction


class DirectionInline(admin.TabularInline):
    model = Direction
    extra = 0
    fields = ('order', 'name', 'slug', 'duration')
    ordering = ('order', 'name')


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'order', 'slug')
    list_editable = ('order',)
    search_fields = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    inlines = (DirectionInline,)


@admin.register(Direction)
class DirectionAdmin(admin.ModelAdmin):
    list_display = ('name', 'department', 'order', 'slug')
    list_filter = ('department',)
    list_editable = ('order',)
    search_fields = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
