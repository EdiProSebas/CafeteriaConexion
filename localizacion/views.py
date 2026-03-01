from django.shortcuts import render

def ver(request):
    return render(request, "localizacion/ver.html")