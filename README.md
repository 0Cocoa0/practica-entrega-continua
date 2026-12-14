# Práctica Final DevOps — CI/CD con GitHub Actions, Docker Hub y Render

Aplicación web **"Hola Mundo"** en Python (Flask) con pruebas unitarias, empaquetada en Docker y desplegada automáticamente a producción en Render.com mediante GitHub Actions.

## Enlaces del proyecto
- **Imagen en Docker Hub:** https://hub.docker.com/r/cockoak/hola-mundo-py
- **Aplicación en producción (Render):** https://hola-mundo-py.onrender.com

## Pipeline CI/CD (`.github/workflows/ci-cd.yml`)
Al hacer `push` a `main`, GitHub Actions ejecuta automáticamente:
1. **Instalación de dependencias** (`pip install -r requirements.txt`).
2. **Pruebas unitarias** (`pytest -v` sobre `tests/test_app.py`).
3. **Build y push a Docker Hub** (`cockoak/hola-mundo-py:latest` y tag del commit).
4. **Despliegue automático en producción** en Render.com vía API.

## Uso local
```bash
# Instalar dependencias y correr pruebas unitarias
pip install -r requirements.txt
pytest -v

# Construir y ejecutar en Docker
docker build -t cockoak/hola-mundo-py:latest .
docker run -d -p 5000:5000 cockoak/hola-mundo-py:latest
```
