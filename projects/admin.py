from django.contrib import admin
from .models import Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "category",
        "status",
        "display_order",
        "updated_at",
    )
    list_filter = ("status", "category", "visual_style")
    search_fields = ("title", "category", "summary", "slug")
    ordering = ("display_order", "-created_at")
    readonly_fields = ("created_at", "updated_at")
    prepopulated_fields = {"slug": ("title",)}
    list_editable = ("status", "display_order")
