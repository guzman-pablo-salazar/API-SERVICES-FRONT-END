from django.urls import path
from . import views

urlpatterns = [
path("tareas/", views.lista, name="lista"),
path("", views.lista, name="lista"),
path("tarea/nueva", views.crear, name="crear"),
path("tarea/<int:tarea_id>/eliminar", views.eliminar, name="eliminar"),
path("tarea/<int:tarea_id>/completar", views.completar, name="completar"),

]