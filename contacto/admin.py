from django.contrib import admin
from .models import MensajeContacto


@admin.register(MensajeContacto)
class MensajeContactoAdmin(admin.ModelAdmin):
    list_display = ("creado_en", "nombre", "email")
    search_fields = ("nombre", "email", "mensaje")
    list_filter = ("creado_en",)