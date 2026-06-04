from django.contrib import admin
from django.db import models
from django.utils.html import format_html
from ckeditor.widgets import CKEditorWidget

from backend.admin_utils import ClickableRowMixin
from .models import News, NewsCategory


@admin.register(NewsCategory)
class NewsCategoryAdmin(ClickableRowMixin, admin.ModelAdmin):
    list_display = ('id', 'name_ru', 'slug', 'order', 'is_active')
    list_filter = ('is_active',)
    ordering = ('order', 'id')
    search_fields = ('name_ru', 'name_en', 'name_kg', 'slug')


@admin.register(News)
class NewsAdmin(ClickableRowMixin, admin.ModelAdmin):
    list_display = ('id', 'title_ru', 'category', 'date', 'is_hot', 'is_main', 'is_active', 'thumb')
    list_editable = ('is_active', 'is_hot')
    list_filter = ('is_active', 'category', 'is_hot', 'is_main')
    search_fields = ('title_ru', 'title_en', 'title_kg')
    ordering = ('-date', '-id')
    date_hierarchy = 'date'
    autocomplete_fields = ('category',)
    formfield_overrides = {
        models.TextField: {'widget': CKEditorWidget},
    }
    fieldsets = (
        ('Основное', {
            'fields': ('category', 'date', 'image', ('is_active', 'is_hot', 'is_main')),
        }),
        ('Заголовок и текст (русский)', {
            'fields': ('title_ru', 'short_description_ru', 'description_ru'),
        }),
        ('Перевод — English', {
            'classes': ('ik-collapsible',),
            'fields': ('title_en', 'short_description_en', 'description_en'),
        }),
        ('Котормо — Кыргызча', {
            'classes': ('ik-collapsible',),
            'fields': ('title_kg', 'short_description_kg', 'description_kg'),
        }),
    )

    @admin.display(description='Превью')
    def thumb(self, obj):
        if not obj.image:
            return '-'
        return format_html('<img src="{}" width="60" height="40" style="object-fit:cover;border-radius:4px;"/>', obj.image.url)
