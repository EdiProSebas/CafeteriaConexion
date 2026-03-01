from django.shortcuts import render
from .models import Colaborador

def detalle(request):
    colaboradores = Colaborador.objects.filter(activo=True)
    return render(request, "empresa/detalle.html", {"colaboradores": colaboradores})