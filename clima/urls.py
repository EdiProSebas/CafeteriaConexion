from django.urls import path
from . import views

app_name = "clima"

urlpatterns = [
    path("", views.ver, name="ver"),
    path("api/actual/", views.api_clima_actual, name="api_actual"),
]