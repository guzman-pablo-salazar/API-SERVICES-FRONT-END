from django.urls import path
from . import views


urlpatterns = [
    path ("tareas/", views.lista, name="lista"),
    path ("",views.lista, name="lista"),
    path ("tareas/nueva",views.crear, name="crear"),
]