from django.contrib import messages
from django.shortcuts import render, redirect 
from django.views.decorators.http import require_POST
from . import api 
import requests 

MESSAGE_ERROR = "Ups estamos presentando un problema, intenta más tarde"

# Create your views here.

def lista(request):
    try:
        tareas = api.listar()
        error = None
    except requests.RequestException:
        tareas = []
        error = "No se pudo conectar con la API"

    return render(request, "tareas/lista.html", {"tareas": tareas})

@require_POST
def crear(request):
    try:
        titulo = request.POST["titulo"]
        api.crear_tarea(titulo)
        messages.success(request, "Tarea creada exitosamente")
    except requests.RequestException:
        messages.error(request, MESSAGE_ERROR)
    return redirect("lista")

@require_POST
def completar(request, tarea_id):
    try: 
        api.completar(tarea_id)
    except requests.RequestException:
        messages.error(request, MESSAGE_ERROR)
    return redirect("lista")

@require_POST
def eliminar(request, tarea_id):
    try:
        api.eliminar(tarea_id)
        messages.success(request, "Tarea eliminada exitosamente")
    except requests.RequestException:
        messages.error(request, MESSAGE_ERROR)
    return redirect("lista")
           

