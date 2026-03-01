from django.contrib import admin
from .models import Oferta


@admin.register(Oferta)
class OfertaAdmin(admin.ModelAdmin):
    list_display = ("titulo", "precio_oferta", "vigente")
    list_filter = ("vigente",)
    search_fields = ("titulo", "descripcion")