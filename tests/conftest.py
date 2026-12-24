"""Configura uma aplicação e um cliente isolados para cada teste."""

import pytest

from taskflow import create_app


@pytest.fixture
def app(tmp_path):
    """Cria uma aplicação de teste com um banco temporário."""
    caminho_banco = tmp_path / "teste.sqlite3"
    return create_app({"TESTING": True, "DATABASE": str(caminho_banco)})


@pytest.fixture
def cliente(app):
    """Permite fazer requisições sem iniciar o servidor web."""
    return app.test_client()
