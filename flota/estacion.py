from django.db import models
from flota.ruta import Ruta


class Estacion(models.Model):
    nombre = models.CharField(max_length=100)
    ruta = models.ForeignKey(Ruta, on_delete=models.CASCADE)
    orden = models.IntegerField()
    latitud = models.FloatField()
    longitud = models.FloatField()

    def __str__(self):
        return self.nombre + " - " + str(self.ruta)
