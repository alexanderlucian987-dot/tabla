from django.db import models


class Alumno(models.Model):
    GRADOS = [(1, "1"), (2, "2"), (3, "3")]
    CLASIFICACIONES = [
        ("Regular", "Regular"),
        ("Irregular", "Irregular"),
        ("Extraordinario", "Extraordinario"),
    ]
    MATERIAS = ["espanol", "fisica", "matematicas", "ingles", "ciencias", "filosofia"]

    nombre = models.CharField(max_length=150)
    grado = models.PositiveSmallIntegerField(choices=GRADOS, default=1)
    clasificacion = models.CharField(
        max_length=20, choices=CLASIFICACIONES, default="Regular"
    )
    espanol = models.PositiveSmallIntegerField("Español", default=8)
    fisica = models.PositiveSmallIntegerField("Física", default=8)
    matematicas = models.PositiveSmallIntegerField("Matemáticas", default=8)
    ingles = models.PositiveSmallIntegerField("Inglés", default=8)
    ciencias = models.PositiveSmallIntegerField("Ciencias Naturales", default=8)
    filosofia = models.PositiveSmallIntegerField("Filosofía", default=8)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return self.nombre

    @property
    def promedio(self):
        notas = [getattr(self, m) for m in self.MATERIAS]
        return sum(notas) / len(notas)

    @property
    def aprobado(self):
        return self.promedio >= 6
