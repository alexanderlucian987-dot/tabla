from django.core.management.base import BaseCommand

from alumnos.models import Alumno

# nombre, grado, español, física, matemáticas, inglés, ciencias, filosofía
DATOS = [
    ("Alejandro Ramírez Castillo", 3, 8, 9, 7, 10, 8, 9),
    ("Valeria Mendoza Torres", 2, 7, 8, 9, 8, 7, 9),
    ("Sebastián Navarro Cruz", 1, 6, 7, 8, 7, 6, 8),
    ("Camila Herrera Salgado", 3, 9, 10, 9, 8, 10, 9),
    ("Leonardo Fuentes Morales", 2, 5, 7, 6, 8, 6, 7),
    ("Daniela Ríos Velázquez", 1, 8, 8, 7, 9, 8, 10),
    ("Emiliano Vargas Medina", 1, 6, 6, 7, 5, 8, 7),
    ("Renata Castillo Flores", 2, 10, 9, 10, 9, 8, 10),
    ("Mateo Aguilar Domínguez", 3, 7, 6, 8, 7, 9, 8),
    ("Fernanda Cabrera Soto", 1, 5, 4, 6, 7, 5, 6),
    ("Gael Villanueva Reyes", 2, 9, 8, 7, 9, 8, 9),
    ("Ximena Paredes Lozano", 3, 8, 7, 8, 6, 9, 8),
    ("Diego Santillán Ortega", 1, 6, 5, 7, 6, 7, 5),
    ("Regina Montes Delgado", 2, 10, 9, 8, 10, 9, 10),
    ("Nicolás Esquivel Romero", 3, 7, 8, 6, 7, 8, 7),
    ("Mariana Castañeda Luna", 1, 9, 9, 8, 7, 10, 9),
    ("Ángel Benítez Carrillo", 2, 4, 6, 5, 7, 5, 6),
    ("Natalia Serrano Méndez", 3, 8, 9, 8, 8, 7, 9),
    ("Rodrigo Salinas Vega", 1, 6, 7, 6, 8, 7, 6),
    ("Andrea Quintana Robles", 2, 9, 10, 8, 9, 9, 10),
    ("Mauricio Beltrán Silva", 3, 5, 5, 6, 4, 7, 5),
    ("Sofía Galindo Navarro", 1, 10, 8, 9, 9, 10, 8),
    ("Iván Zamora Fuentes", 2, 7, 7, 8, 6, 7, 8),
    ("Abril Escobar Valencia", 3, 6, 8, 7, 5, 6, 7),
    ("Carlos Treviño Campos", 1, 8, 7, 9, 8, 9, 7),
    ("Allison Miranda Rangel", 2, 9, 8, 10, 9, 8, 9),
    ("Daniel Ocampo Núñez", 3, 5, 6, 4, 7, 6, 5),
    ("Lucía Barrera Solís", 1, 8, 9, 7, 8, 9, 8),
    ("Axel Contreras Ponce", 2, 6, 7, 5, 6, 8, 7),
    ("Paulina Méndez Tapia", 3, 10, 9, 9, 10, 8, 9),
]


class Command(BaseCommand):
    help = "Carga los 30 alumnos de ejemplo si la tabla está vacía."

    def handle(self, *args, **options):
        if Alumno.objects.exists():
            self.stdout.write("Ya hay alumnos; no se cargó nada.")
            return
        Alumno.objects.bulk_create(
            [
                Alumno(
                    nombre=n, grado=g, espanol=es, fisica=fi,
                    matematicas=ma, ingles=ing, ciencias=ci, filosofia=fil,
                )
                for n, g, es, fi, ma, ing, ci, fil in DATOS
            ]
        )
        self.stdout.write(self.style.SUCCESS(f"{len(DATOS)} alumnos creados."))
