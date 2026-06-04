from django.contrib import admin


class ClickableRowMixin:
    """Кликабельные строки списка + сворачивание секций в форме редактирования."""

    save_on_top = True

    class Media:
        js = (
            "admin/js/row_click.js",
            "admin/js/fieldset_collapse.js",
        )
