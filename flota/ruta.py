from django.db import models


class Ruta(models.Model):
    codigo = models.CharField(max_length=10)
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()

    def __str__(self):
        return self.codigo + " - " + self.nombre
