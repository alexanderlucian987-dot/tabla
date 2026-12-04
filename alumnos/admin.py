from django.contrib import admin

from .models import Alumno


@admin.register(Alumno)
class AlumnoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "grado", "clasificacion")
    list_filter = ("grado", "clasificacion")
    search_fields = ("nombre",)
