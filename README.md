# Registro Escolar (Django)

## Correr en local
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_alumnos
python manage.py createsuperuser   # opcional, para /admin/
python manage.py runserver
```

## Desplegar en Render
1. Sube esta carpeta a un repositorio de GitHub.
2. En Render: **New +  →  Blueprint** y elige el repositorio (usa `render.yaml`).
3. Render crea la base de datos PostgreSQL y el servicio web automáticamente.
4. Para entrar a `/admin/`, abre la **Shell** del servicio y ejecuta:
   `python manage.py createsuperuser`
   (la Shell puede requerir plan de pago; alternativa: crea el usuario una vez con
   la variable `DATABASE_URL` externa desde tu computadora.)
