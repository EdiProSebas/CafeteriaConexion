from django.db import models


class Oferta(models.Model):
    titulo = models.CharField(max_length=150)
    descripcion = models.TextField()
    precio_oferta = models.DecimalField(max_digits=10, decimal_places=2)
    imagen = models.ImageField(upload_to="ofertas/", null=True, blank=True)
    vigente = models.BooleanField(default=True)

    class Meta:
        ordering = ["-id"]

    def __str__(self):
        return self.titulo