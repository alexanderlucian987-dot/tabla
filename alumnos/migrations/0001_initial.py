from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Alumno",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("nombre", models.CharField(max_length=150)),
                ("grado", models.PositiveSmallIntegerField(choices=[(1, "1"), (2, "2"), (3, "3")], default=1)),
                ("clasificacion", models.CharField(choices=[("Regular", "Regular"), ("Irregular", "Irregular"), ("Extraordinario", "Extraordinario")], default="Regular", max_length=20)),
                ("espanol", models.PositiveSmallIntegerField(default=8, verbose_name="Español")),
                ("fisica", models.PositiveSmallIntegerField(default=8, verbose_name="Física")),
                ("matematicas", models.PositiveSmallIntegerField(default=8, verbose_name="Matemáticas")),
                ("ingles", models.PositiveSmallIntegerField(default=8, verbose_name="Inglés")),
                ("ciencias", models.PositiveSmallIntegerField(default=8, verbose_name="Ciencias Naturales")),
                ("filosofia", models.PositiveSmallIntegerField(default=8, verbose_name="Filosofía")),
            ],
            options={"ordering": ["id"]},
        ),
    ]
