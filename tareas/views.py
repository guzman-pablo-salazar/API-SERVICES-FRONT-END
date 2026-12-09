from django.shortcuts import render
from . import api
import requests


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
# Create your views here.
