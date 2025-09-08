from django.shortcuts import render

def home(request):
    return render(request, "principal/home.html")

def gallery(request):
    return render(request, "principal/gallery.html")

def about(request):
    return render(request, "principal/about.html")

def agents(request):
    return render(request, "principal/agents.html")

def weapons(request):
    return render(request, "principal/weapons.html")
def buscar(request):
    return render(request, "principal/buscar.html")
def buscar(request):
    query = request.GET.get("q") 
    resultados = []

    if query:
        resultados = [f"Resultado de prueba para: {query}"]

    return render(request, "principal/buscar.html", {"resultados": resultados, "query": query})
def faq(request):
    preguntas = [
        {"pregunta": "¿Qué es Valorant?", "respuesta": "Es un juego de disparos táctico en equipos desarrollado por Riot Games."},
        {"pregunta": "¿Cómo puedo jugar Valorant?", "respuesta": "Debes descargar el juego desde el sitio oficial de Riot Games y crear una cuenta."},
        {"pregunta": "¿Cuáles son los requisitos mínimos para jugar?", "respuesta": "Se recomienda tener al menos 4GB de RAM y una tarjeta gráfica compatible con DirectX 11."},
        {"pregunta": "¿Valorant es gratuito?", "respuesta": "Sí, Valorant es completamente gratuito."},
        {"pregunta": "¿Cuántos agentes hay en Valorant?", "respuesta": "Actualmente hay más de 20 agentes disponibles, cada uno con habilidades únicas."},
        {"pregunta": "¿Puedo jugar Valorant en consolas?", "respuesta": "Si.Esta disponible en Xbox Series S /XS y Play 5."},
        {"pregunta": "¿Cómo reporto a un jugador?", "respuesta": "Puedes reportar jugadores desde el menú de puntuación al final de la partida."},
        {"pregunta": "¿Valorant tiene modo competitivo?", "respuesta": "Sí, existe un modo competitivo con rangos y clasificación."},
    ]
    return render(request, 'principal/faq.html', {"preguntas": preguntas})
    
    return render(request, 'principal/faq.html', {"preguntas": preguntas})
def gallery(request):
    imagenes = [
        "https://static.wikia.nocookie.net/valorant/images/2/2e/Valorant_Key_Art_2023.jpg",
        "https://static.wikia.nocookie.net/valorant/images/1/1e/Valorant_agents.jpg",
    ]
    return render(request, 'principal/gallery.html', {"imagenes": imagenes})




