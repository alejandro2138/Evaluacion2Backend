from django.contrib import admin
from .models import Agente

@admin.register(Agente)
class AgenteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'rol', 'created', 'updated')
    search_fields = ('nombre', 'rol')
    list_filter = ('rol',)