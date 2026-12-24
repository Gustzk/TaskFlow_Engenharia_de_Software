"""Cria e configura a aplicação web do TaskFlow."""

from pathlib import Path

from flask import Flask, render_template


def create_app(test_config=None):
    """Monta a aplicação e prepara o banco de dados usado pelo sistema."""
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        DATABASE=str(Path(app.instance_path) / "taskflow.sqlite3"),
    )

    if test_config is not None:
        app.config.update(test_config)

    # Cria a pasta local onde o SQLite guarda os dados do projeto.
    Path(app.instance_path).mkdir(parents=True, exist_ok=True)

    from . import db

    db.init_app(app)

    # Garante que a tabela exista quando a aplicação iniciar.
    with app.app_context():
        db.init_db()

    from .tasks import bp as tarefas_bp

    app.register_blueprint(tarefas_bp)

    @app.get("/health")
    def health_check():
        """Confirma que a aplicação está ativa."""
        return {"status": "ok", "aplicacao": "TaskFlow"}

    @app.get("/")
    def pagina_inicial():
        """Abre a tela principal de gerenciamento de tarefas."""
        return render_template("tarefas.html")

    return app
