from django.db import models


class Conductor(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    cedula = models.CharField(max_length=20)
    telefono = models.CharField(max_length=20)
    licencia = models.CharField(max_length=20)
    categoria = models.CharField(max_length=10)

    def __str__(self):
        return self.nombre + " " + self.apellido
