from django.contrib import admin
from django.db import models
from django.utils.html import format_html
from ckeditor.widgets import CKEditorWidget

from backend.admin_utils import ClickableRowMixin
from .models import Department, DepartmentCategory, DepartmentLeader


@admin.register(DepartmentCategory)
class DepartmentCategoryAdmin(ClickableRowMixin, admin.ModelAdmin):
    list_display = ('id', 'name_ru', 'slug', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('name_ru', 'name_en', 'name_kg', 'slug')
    ordering = ('order', 'id')


@admin.register(Department)
class DepartmentAdmin(ClickableRowMixin, admin.ModelAdmin):
    list_display = ('id', 'title_ru', 'category', 'order', 'is_active', 'icon_preview')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active', 'category')
    search_fields = ('title_ru', 'title_en', 'title_kg')
    ordering = ('order', 'id')
    autocomplete_fields = ('category',)
    formfield_overrides = {
        models.TextField: {'widget': CKEditorWidget},
    }
    fieldsets = (
        ('Основное', {
            'fields': ('category', 'icon', 'order', 'is_active'),
        }),
        ('Название и описание (русский)', {
            'fields': ('title_ru', 'short_description_ru'),
        }),
        ('Перевод — English', {
            'classes': ('ik-collapsible',),
            'fields': ('title_en', 'short_description_en'),
        }),
        ('Котормо — Кыргызча', {
            'classes': ('ik-collapsible',),
            'fields': ('title_kg', 'short_description_kg'),
        }),
    )

    @admin.display(description='Иконка')
    def icon_preview(self, obj):
        if not obj.icon:
            return '-'
        if str(obj.icon.name).lower().endswith('.svg'):
            return 'SVG'
        return format_html('<img src="{}" width="40" height="40" style="object-fit:cover;border-radius:4px;"/>', obj.icon.url)


@admin.register(DepartmentLeader)
class DepartmentLeaderAdmin(ClickableRowMixin, admin.ModelAdmin):
    list_display = ('id', 'full_name', 'department', 'email', 'phone', 'photo_preview')
    list_filter = ('department',)
    search_fields = ('full_name', 'position_ru', 'position_en', 'position_kg')
    autocomplete_fields = ('department',)
    fieldsets = (
        ('Основное', {
            'fields': ('department', 'full_name', 'photo', 'phone', 'email'),
        }),
        ('Должность и адрес (русский)', {
            'fields': ('position_ru', 'address_ru'),
        }),
        ('Перевод — English', {
            'classes': ('ik-collapsible',),
            'fields': ('position_en', 'address_en'),
        }),
        ('Котормо — Кыргызча', {
            'classes': ('ik-collapsible',),
            'fields': ('position_kg', 'address_kg'),
        }),
    )

    @admin.display(description='Фото')
    def photo_preview(self, obj):
        if not obj.photo:
            return '-'
        return format_html('<img src="{}" width="40" height="40" style="object-fit:cover;border-radius:4px;"/>', obj.photo.url)
