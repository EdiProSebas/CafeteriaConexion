from django.shortcuts import render
from .models import Producto

def listado(request):
    productos = Producto.objects.filter(activo=True)
    return render(request, "productos/listado.html", {"productos": productos})