from django.db import models

class Agente(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    rol = models.CharField(max_length=50)
    imagen = models.ImageField(upload_to='agentes/')
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nombre