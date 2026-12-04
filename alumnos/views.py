import json

from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from django.views.decorators.http import require_http_methods

from .models import Alumno

CLASIFICACIONES = [c[0] for c in Alumno.CLASIFICACIONES]


def _nota(valor):
    """Convierte a entero y limita entre 1 y 10."""
    try:
        return max(1, min(10, int(valor)))
    except (TypeError, ValueError):
        return 1


def index(request):
    return render(request, "alumnos/index.html", {"alumnos": Alumno.objects.all()})


@require_http_methods(["POST"])
def crear(request):
    alumno = Alumno.objects.create(nombre="Nuevo alumno")
    return JsonResponse({"id": alumno.pk}, status=201)


@require_http_methods(["POST", "DELETE"])
def detalle(request, pk):
    alumno = get_object_or_404(Alumno, pk=pk)

    if request.method == "DELETE":
        alumno.delete()
        return JsonResponse({"ok": True})

    try:
        datos = json.loads(request.body or "{}")
    except json.JSONDecodeError:
        return JsonResponse({"error": "JSON inválido"}, status=400)

    if "nombre" in datos:
        alumno.nombre = str(datos["nombre"]).strip()[:150] or "Sin nombre"
    if datos.get("grado") in (1, 2, 3, "1", "2", "3"):
        alumno.grado = int(datos["grado"])
    if datos.get("clasificacion") in CLASIFICACIONES:
        alumno.clasificacion = datos["clasificacion"]
    for materia in Alumno.MATERIAS:
        if materia in datos:
            setattr(alumno, materia, _nota(datos[materia]))

    alumno.save()
    return JsonResponse({"ok": True, "promedio": round(alumno.promedio, 2)})
