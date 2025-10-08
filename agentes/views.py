from django.shortcuts import render
from .models import Agente
from django.core.paginator import Paginator

def lista_agentes(request):
    agentes_list = Agente.objects.all().order_by('-created')
    paginator = Paginator(agentes_list, 5)  # 5 agentes por página
    page_number = request.GET.get('page')
    agentes = paginator.get_page(page_number)
    return render(request, 'agentes/lista_agentes.html', {'agentes': agentes})
