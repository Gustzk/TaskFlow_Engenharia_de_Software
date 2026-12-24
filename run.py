"""Ponto de entrada para iniciar o servidor local do TaskFlow."""

from taskflow import create_app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
