from django.shortcuts import render
from noticias.models import Noticia

def home(request):
    noticia = Noticia.objects.order_by("-fecha").first()
    return render(request, "core/home.html", {"noticia": noticia})