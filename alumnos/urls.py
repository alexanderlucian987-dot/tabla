from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("api/alumnos/", views.crear, name="crear"),
    path("api/alumnos/<int:pk>/", views.detalle, name="detalle"),
]
