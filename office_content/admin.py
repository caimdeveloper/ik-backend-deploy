from django.contrib import admin
from django.db import models
from django.utils.html import format_html
from ckeditor.widgets import CKEditorWidget

from backend.admin_utils import ClickableRowMixin
from .models import Employee, LeadershipMember, OfficialDocument, ProcurementItem, Project


@admin.register(LeadershipMember)
class LeadershipMemberAdmin(ClickableRowMixin, admin.ModelAdmin):
    list_display = ('id', 'full_name_ru', 'position_ru', 'order', 'is_active', 'photo_preview')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active',)
    search_fields = (
        'full_name_ru',
        'full_name_en',
        'full_name_kg',
        'position_ru',
        'position_en',
        'position_kg',
    )
    ordering = ('order', 'id')
    fieldsets = (
        ('Основное', {
            'fields': ('photo', 'order', 'is_active'),
        }),
        ('ФИО и должность (русский)', {
            'fields': ('full_name_ru', 'position_ru'),
        }),
        ('Перевод — English', {
            'classes': ('ik-collapsible',),
            'fields': ('full_name_en', 'position_en'),
        }),
        ('Котормо — Кыргызча', {
            'classes': ('ik-collapsible',),
            'fields': ('full_name_kg', 'position_kg'),
        }),
    )

    @admin.display(description='Фото')
    def photo_preview(self, obj):
        if not obj.photo:
            return '-'
        return format_html(
            '<img src="{}" width="40" height="40" style="object-fit:cover;border-radius:4px;"/>',
            obj.photo.url,
        )


@admin.register(Employee)
class EmployeeAdmin(ClickableRowMixin, admin.ModelAdmin):
    list_display = ('id', 'full_name_ru', 'position_ru', 'phone', 'email', 'order', 'is_active', 'photo_preview')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active',)
    search_fields = (
        'full_name_ru',
        'full_name_en',
        'full_name_kg',
        'position_ru',
        'position_en',
        'position_kg',
        'phone',
        'email',
    )
    ordering = ('order', 'id')
    fieldsets = (
        ('Основное', {
            'fields': ('photo', 'phone', 'email', 'order', 'is_active'),
        }),
        ('ФИО и должность (русский)', {
            'fields': ('full_name_ru', 'position_ru'),
        }),
        ('Перевод — English', {
            'classes': ('ik-collapsible',),
            'fields': ('full_name_en', 'position_en'),
        }),
        ('Котормо — Кыргызча', {
            'classes': ('ik-collapsible',),
            'fields': ('full_name_kg', 'position_kg'),
        }),
    )

    @admin.display(description='Фото')
    def photo_preview(self, obj):
        if not obj.photo:
            return '-'
        return format_html(
            '<img src="{}" width="40" height="40" style="object-fit:cover;border-radius:4px;"/>',
            obj.photo.url,
        )


@admin.register(OfficialDocument)
class OfficialDocumentAdmin(ClickableRowMixin, admin.ModelAdmin):
    list_display = ('id', 'title_ru', 'category', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active', 'category')
    search_fields = ('title_ru', 'title_en', 'title_kg')
    ordering = ('order', 'id')
    fieldsets = (
        ('Основное', {
            'fields': ('category', 'order', 'is_active'),
        }),
        ('Название и файл (русский)', {
            'fields': ('title_ru', 'file_ru'),
        }),
        ('Перевод — English', {
            'classes': ('ik-collapsible',),
            'fields': ('title_en', 'file_en'),
        }),
        ('Котормо — Кыргызча', {
            'classes': ('ik-collapsible',),
            'fields': ('title_kg', 'file_kg'),
        }),
    )


@admin.register(ProcurementItem)
class ProcurementItemAdmin(ClickableRowMixin, admin.ModelAdmin):
    list_display = ('id', 'title_ru', 'type', 'amount_som', 'deadline', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active', 'type')
    search_fields = ('title_ru', 'title_en', 'title_kg')
    ordering = ('order', 'deadline', 'id')
    formfield_overrides = {
        models.TextField: {'widget': CKEditorWidget},
    }
    fieldsets = (
        ('Основное', {
            'fields': ('type', 'amount_som', 'deadline', 'order', 'is_active'),
        }),
        ('Название и описание (русский)', {
            'fields': ('title_ru', 'description_ru'),
        }),
        ('Перевод — English', {
            'classes': ('ik-collapsible',),
            'fields': ('title_en', 'description_en'),
        }),
        ('Котормо — Кыргызча', {
            'classes': ('ik-collapsible',),
            'fields': ('title_kg', 'description_kg'),
        }),
    )


@admin.register(Project)
class ProjectAdmin(ClickableRowMixin, admin.ModelAdmin):
    list_display = ('id', 'title_ru', 'type', 'order', 'is_active', 'image_preview')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active', 'type')
    search_fields = ('title_ru', 'title_en', 'title_kg')
    ordering = ('order', 'id')
    formfield_overrides = {
        models.TextField: {'widget': CKEditorWidget},
    }
    fieldsets = (
        ('Основное', {
            'fields': ('type', 'image', 'order', 'is_active'),
        }),
        ('Название и описание (русский)', {
            'fields': ('title_ru', 'description_ru', 'implementation_period_ru'),
        }),
        ('Перевод — English', {
            'classes': ('ik-collapsible',),
            'fields': ('title_en', 'description_en', 'implementation_period_en'),
        }),
        ('Котормо — Кыргызча', {
            'classes': ('ik-collapsible',),
            'fields': ('title_kg', 'description_kg', 'implementation_period_kg'),
        }),
    )

    @admin.display(description='Превью')
    def image_preview(self, obj):
        if not obj.image:
            return '-'
        return format_html(
            '<img src="{}" width="60" height="40" style="object-fit:cover;border-radius:4px;"/>',
            obj.image.url,
        )
