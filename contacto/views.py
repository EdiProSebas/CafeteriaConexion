from django.shortcuts import render
from django.contrib import messages
from .models import MensajeContacto

def formulario(request):
    if request.method == "POST":
        nombre = request.POST.get("nombre", "").strip()
        email = request.POST.get("email", "").strip()
        mensaje = request.POST.get("mensaje", "").strip()

        if not nombre or not email or not mensaje:
            messages.error(request, "Completa todos los campos.")
        else:
            MensajeContacto.objects.create(
                nombre=nombre,
                email=email,
                mensaje=mensaje,
            )
            messages.success(request, "Mensaje guardado correctamente.")
            # dejamos el form limpio
            return render(request, "contacto/form.html")

    return render(request, "contacto/form.html")