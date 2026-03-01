from django.shortcuts import render
from .models import Oferta

def listado(request):
    ofertas = Oferta.objects.filter(vigente=True)
    return render(request, "ofertas/listado.html", {"ofertas": ofertas})