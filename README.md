# Quadra — Flask + PostgreSQL

Portal para ubicar y calificar puestos de comida callejera.
Incluye autenticación, CRUD de puestos y reseñas, subida de fotos y vistas HTML.

## Requisitos

- Python 3.10+
- PostgreSQL 14+ (o Docker)

## Arranque rápido (Docker recomendado)

```bash
docker compose up -d          # levanta Postgres
python -m venv venv
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python run.py
```

Abrir: http://localhost:5050

## Configuración

- La app lee `DATABASE_URL` del `.env`. Por defecto: `postgresql+psycopg://postgres:postgres@localhost:5432/quadra`.
- Las imágenes se guardan en `app/static/uploads/`.

## Estructura

```
quadra/
├─ app/
│  ├─ static/uploads/
│  ├─ templates/
│  │  ├─ base.html, landing.html, home.html, login.html, signup.html,
│  │  ├─ puestos_list.html, puesto_form.html, puesto_detail.html
│  ├─ __init__.py
│  ├─ models.py
│  ├─ auth.py
│  └─ puestos.py
├─ documentation/
│  ├─ db/
│  │  └─ Diagrama DB.png
│  └─ flows/
│     ├─ Login-Registro.png
│     └─ NuevoPuesto.png
├─ config.py
├─ run.py
├─ .env.example
├─ docker-compose.yml
└─ requirements.txt
```

## Notas para checkpoints

- CP1: Este repo + prototipo en PDF (exporta desde Figma/Whimsical).
- CP2: ERD en `documentation/db` y flujos en `documentation/flows`.
- CP3: Capturas de landing/home/login/signup + video corto.
- CP4: Video de registro, login y persistencia de sesión (recarga y sigue logueado).
- CP5: Home muestra contenido dinámico y botón “Nuevo puesto” solo con sesión.
