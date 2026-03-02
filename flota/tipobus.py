from django.db import models


class TipoBus(models.Model):
    nombre = models.CharField(max_length=50)
    capacidad = models.IntegerField()
    descripcion = models.TextField()

    def __str__(self):
        return self.nombre
