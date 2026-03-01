from django.urls import path
from . import views

app_name = "localizacion"

urlpatterns = [
    path("", views.ver, name="ver"),
]