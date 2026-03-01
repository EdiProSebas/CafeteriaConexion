from django.db import models


class Colaborador(models.Model):
    nombre = models.CharField(max_length=120)
    cargo = models.CharField(max_length=120)
    foto = models.ImageField(upload_to="colaboradores/", null=True, blank=True)
    activo = models.BooleanField(default=True)

    class Meta:
        ordering = ["nombre"]

    def __str__(self):
        return f"{self.nombre} - {self.cargo}"