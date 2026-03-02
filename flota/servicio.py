from django.db import models
from flota.conductor import Conductor
from flota.bus import Bus
from flota.ruta import Ruta


class Servicio(models.Model):
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE)
    ruta = models.ForeignKey(Ruta, on_delete=models.CASCADE)
    conductor = models.ForeignKey(Conductor, on_delete=models.CASCADE)
    numero = models.CharField(max_length=20)
    fecha = models.DateField()
    hora = models.TimeField()
    estado = models.CharField(max_length=20)

    def __str__(self):
        return self.numero
