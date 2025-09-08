from django.db import models

class Agente(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    imagen_url = models.URLField()

    def __str__(self):
        return self.nombre
