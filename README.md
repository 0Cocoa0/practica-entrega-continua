# Práctica Entrega Continua - Hola Mundo (Python + Docker)

Aplicación web "Hola Mundo" creada con Python y Flask, empaquetada en un contenedor Docker.

## Comandos

```bash
# Construir la imagen
docker build -t <tu-usuario>/hola-mundo-py:latest .

# Ejecutar el contenedor localmente
docker run -d -p 5000:5000 --name hola-mundo-py <tu-usuario>/hola-mundo-py:latest

# Subir la imagen a Docker Hub
docker login
docker push <tu-usuario>/hola-mundo-py:latest
```
