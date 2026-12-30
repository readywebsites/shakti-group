from django.contrib import admin
from .models import Project, ProjectGalleryImage


class ProjectGalleryInline(admin.TabularInline):
    model = ProjectGalleryImage
    extra = 1


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("name", "status", "category", "location", "is_featured", "display_order")
    list_filter = ("status", "category", "is_featured")
    search_fields = ("name", "location", "specifications")
    prepopulated_fields = {"slug": ("name",)}
    inlines = [ProjectGalleryInline]
