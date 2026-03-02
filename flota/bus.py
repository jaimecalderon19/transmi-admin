from django.db import models
from flota.tipobus import TipoBus


class Bus(models.Model):
    numero = models.IntegerField()
    placa = models.CharField(max_length=10)
    modelo = models.CharField(max_length=50)
    marca = models.CharField(max_length=50)
    año = models.IntegerField()
    tipo = models.ForeignKey(TipoBus, on_delete=models.CASCADE)
    empresa = models.CharField(max_length=50)
    activo = models.BooleanField()

    def __str__(self):
        return str(self.numero) + " - " + self.placa
