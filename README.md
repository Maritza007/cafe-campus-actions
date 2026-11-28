# Café Campus API - Demo GitHub Actions

Demo para la electiva de Desarrollo Web (Ingeniería de Sistemas, Universidad de Nariño).  
Implementa un pipeline de **CI/CD con GitHub Actions** que ejecuta pruebas automáticas y construye/publica una imagen Docker.

## Qué hace el proyecto

- **API web**: FastAPI con endpoints de consulta de bebidas.
- **Pruebas**: pytest valida salud, datos y reglas de negocio.
- **CI/CD**: GitHub Actions ejecuta pruebas y maneja la imagen Docker.
- **Contenedor**: Dockerfile para empaquetar y ejecutar la app.

## Estructura

```text
.
├── .github/workflows/ci.yml   # Pipeline CI/CD
├── app/
│   ├── __init__.py
│   └── main.py                # API FastAPI
├── tests/
│   ├── __init__.py
│   └── test_main.py           # Pruebas automáticas
├── Dockerfile                 # Imagen Docker
├── requirements.txt           # Dependencias Python
├── .dockerignore
├── .gitignore
└── README.md
```

## Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/` | Información del servicio |
| GET | `/salud` | Estado de la API |
| GET | `/bebidas` | Lista de bebidas |
| GET | `/bebidas/{id}` | Bebida por id (404 si no existe) |

## Ejecutar localmente

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
uvicorn app.main:app --reload
```

Abrir: `http://127.0.0.1:8000/salud`

## Ejecutar con Docker

```bash
docker build -t cafe-campus-api .
docker run --rm -p 8000:8000 cafe-campus-api
```

## Cómo funciona el workflow

Archivo: `.github/workflows/ci.yml`

1. **Disparadores**: `push` a `main`, `pull_request` a `main`, y ejecución manual.
2. **Job `test`**: instala dependencias y ejecuta `pytest -v`.
3. **Job `docker`**: depende de `test`. Construye la imagen siempre; **solo publica en GHCR** cuando el evento es push a `main`.
4. **Seguridad**: usa `GITHUB_TOKEN` automático de GitHub; no hay credenciales quemadas en el código.

## Demo del caso de error (PR)

1. Crear rama: `git checkout -b prueba-precio-invalido`
2. En `app/main.py`, agregar una bebida con precio negativo:
   ```python
   {"id": 4, "nombre": "Bebida Error", "categoria": "fria", "precio": -1000},
   ```
3. Hacer commit, push y abrir Pull Request a `main`.
4. El workflow ejecuta pruebas y falla por `test_bebidas_tienen_campos_y_precio_valido`.
5. Corregir el precio, hacer push; el workflow vuelve a pasar.

## Nota GHCR

La imagen se publica en `ghcr.io/<usuario>/<repo>`. Si el push a `main` falla al publicar, revisar en el repo: **Settings > Actions > General > Workflow permissions** y permitir `Read and write permissions`.
