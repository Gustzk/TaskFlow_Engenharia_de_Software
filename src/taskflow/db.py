"""Abre, inicializa e encerra as conexões com o banco SQLite."""

import sqlite3

import click
from flask import current_app, g


def get_db():
    """Retorna a conexão do banco usada na requisição atual."""
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
    return g.db


def close_db(_erro=None):
    """Fecha a conexão ao terminar o contexto da aplicação."""
    conexao = g.pop("db", None)
    if conexao is not None:
        conexao.close()


def init_db():
    """Cria as tabelas descritas no arquivo schema.sql."""
    with current_app.open_resource("schema.sql") as arquivo:
        get_db().executescript(arquivo.read().decode("utf-8"))


def init_app(app):
    """Liga o fechamento do banco e o comando de inicialização ao Flask."""
    app.teardown_appcontext(close_db)

    @app.cli.command("init-db")
    def init_db_command():
        """Cria as tabelas do banco quando o comando for solicitado."""
        init_db()
        click.echo("Banco de dados inicializado.")
