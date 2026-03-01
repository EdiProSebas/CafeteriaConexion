from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),

    path("", include(("core.urls", "core"), namespace="core")),
    path("empresa/", include(("empresa.urls", "empresa"), namespace="empresa")),
    path("productos/", include(("productos.urls", "productos"), namespace="productos")),
    path("ofertas/", include(("ofertas.urls", "ofertas"), namespace="ofertas")),
    path("localizacion/", include(("localizacion.urls", "localizacion"), namespace="localizacion")),
    path("contacto/", include(("contacto.urls", "contacto"), namespace="contacto")),
    path("noticias/", include(("noticias.urls", "noticias"), namespace="noticias")),
    path("clima/", include(("clima.urls", "clima"), namespace="clima")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)