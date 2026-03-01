from django.contrib import admin
from .models import Noticia


@admin.register(Noticia)
class NoticiaAdmin(admin.ModelAdmin):
    list_display = ("fecha", "titulo")
    search_fields = ("titulo", "contenido")
    list_filter = ("fecha",)