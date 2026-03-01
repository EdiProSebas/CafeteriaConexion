from django.urls import path
from . import views

app_name = "ofertas"

urlpatterns = [
    path("", views.listado, name="list"),
]