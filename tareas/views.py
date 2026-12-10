from django.shortcuts import render , redirect
from django.views.decorators.http import require_POST
from . import api
import requests

# Create your views here.

def lista(request):
    try :
        tareas, error = api.listar(), None
    except requests.RequestException:
        tareas, error = [], "No se pudo conectar con la api"

    tareas = [
        {"id":1, "titulo": "Estudiar Django", "hecha": False},
        {"id":2, "titulo": "Practicar HTML", "hecha": True}

    ]
    return render (request, "tareas/lista.html",{"tareas":tareas, "error": error})

@require_POST
def crear(request):
    titulo = request.POST["titulo"]
    api.crear_tareas(titulo)
    return redirect("lista")

