from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_agentes, name='lista_agentes'),
]