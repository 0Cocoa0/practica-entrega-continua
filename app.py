from flask import Flask

app = Flask(__name__)


@app.route("/")
def hola_mundo():
    return """<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Hola Mundo - Práctica Entrega Continua</title>
    <style>
        body {
            font-family: system-ui, -apple-system, sans-serif;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            margin: 0;
            background: linear-gradient(135deg, #0f172a, #1e293b);
            color: #f8fafc;
        }
        .card {
            text-align: center;
            padding: 3rem 4rem;
            border-radius: 1rem;
            background: rgba(255, 255, 255, 0.06);
            box-shadow: 0 20px 50px rgba(0, 0, 0, 0.35);
            border: 1px solid rgba(255, 255, 255, 0.12);
        }
        h1 {
            font-size: 2.5rem;
            margin: 0 0 0.75rem;
            color: #38bdf8;
        }
        p {
            font-size: 1.1rem;
            margin: 0;
            color: #cbd5e1;
        }
    </style>
</head>
<body>
    <div class="card">
        <h1>¡Hola Mundo!</h1>
        <p>Aplicación web en Python (Flask) desplegada automáticamente con GitHub Actions, Docker Hub y Render.</p>
    </div>
</body>
</html>"""


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
