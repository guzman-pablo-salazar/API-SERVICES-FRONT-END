import requests
from django.conf import settings


TIMEOUT = 5

def listar():
    respuesta = requests.get(f"{settings.API_URL}/tareas")
    respuesta.raise_for_status()
    return respuesta.json()

def crear_tareas(titulo:str):
    tarea = {"titulo":titulo,"hecha":False}
    respuesta = requests.post(f"{settings.API_URL}/tareas",json=tarea, timeout=TIMEOUT)
    respuesta.raise_foor_status()
    return respuesta.jason()