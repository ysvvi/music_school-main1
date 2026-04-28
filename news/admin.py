from django.contrib import admin

from .models import NewsItem


@admin.register(NewsItem)
class NewsItemAdmin(admin.ModelAdmin):
    list_display = ("title", "published_at", "created_at")
    list_filter = ("published_at",)
    search_fields = ("title", "summary", "body")
    fields = ("title", "summary", "body", "image", "published_at")
