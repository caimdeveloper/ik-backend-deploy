from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from django.views.generic.base import RedirectView
from rest_framework.authtoken.views import obtain_auth_token

admin.site.site_header = 'Иссык-Куль — Панель управления'
admin.site.site_title = 'Иссык-Куль'
admin.site.index_title = 'Управление контентом'

urlpatterns = [
    path('admin/', admin.site.urls),
    # Корень перенаправляем на админку. Демо-страницы темы Soft UI
    # (admin_soft.urls — фейковый дашборд, Tables/Billing/VR/RTL, демо-логин)
    # намеренно НЕ подключаем: они не относятся к проекту.
    path('', RedirectView.as_view(url='/admin/', permanent=False)),
    path('api/auth/token/', obtain_auth_token, name='api-token-auth'),
    path('api/', include('backend.api_urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
