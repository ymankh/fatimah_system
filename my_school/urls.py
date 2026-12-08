from debug_toolbar.toolbar import debug_toolbar_urls
from django.contrib import admin
from django.urls import path, include, re_path
from django.conf.urls.static import static,settings

urlpatterns = [
    re_path('^admin/', admin.site.urls, name="admin_login"),
    path('', include("grade.urls")),
    path('', include("homepage.urls")),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) + debug_toolbar_urls()
