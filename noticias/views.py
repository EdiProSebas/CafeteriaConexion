from django.shortcuts import render
from .models import Noticia

def listado(request):
    noticias = Noticia.objects.all()
    return render(request, "noticias/listado.html", {"noticias": noticias})