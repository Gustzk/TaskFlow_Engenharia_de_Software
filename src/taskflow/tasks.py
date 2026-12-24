"""Rotas da API para criar e administrar tarefas."""

from flask import Blueprint, jsonify, request

from .db import get_db

bp = Blueprint("tarefas", __name__, url_prefix="/api/tarefas")
STATUS_VALIDOS = {"a_fazer", "em_progresso", "concluida"}


def validar_dados(dados, tarefa_atual=None):
    """Valida e organiza os campos enviados para uma tarefa."""
    if not isinstance(dados, dict):
        return None, "Envie os dados da tarefa em formato JSON."

    titulo_atual = tarefa_atual["titulo"] if tarefa_atual else ""
    descricao_atual = tarefa_atual["descricao"] if tarefa_atual else ""
    status_atual = tarefa_atual["status"] if tarefa_atual else "a_fazer"

    titulo = dados.get("titulo", titulo_atual)
    descricao = dados.get("descricao", descricao_atual)
    status = dados.get("status", status_atual)

    if not isinstance(titulo, str):
        return None, "O título deve ser um texto."
    titulo = titulo.strip()
    if not titulo:
        return None, "O título é obrigatório."
    if len(titulo) > 100:
        return None, "O título deve ter no máximo 100 caracteres."

    if not isinstance(descricao, str):
        return None, "A descrição deve ser um texto."
    descricao = descricao.strip()
    if len(descricao) > 500:
        return None, "A descrição deve ter no máximo 500 caracteres."

    if not isinstance(status, str) or status not in STATUS_VALIDOS:
        return None, "Escolha um status válido para a tarefa."

    return {"titulo": titulo, "descricao": descricao, "status": status}, None


def buscar_tarefa(id_tarefa):
    """Procura uma tarefa pelo identificador informado."""
    linha = get_db().execute(
        "SELECT id, titulo, descricao, status FROM tarefas WHERE id = ?",
        (id_tarefa,),
    ).fetchone()
    return dict(linha) if linha else None


@bp.get("")
def listar_tarefas():
    """Retorna as tarefas cadastradas, começando pelas mais recentes."""
    linhas = get_db().execute(
        "SELECT id, titulo, descricao, status FROM tarefas ORDER BY id DESC"
    ).fetchall()
    return jsonify([dict(linha) for linha in linhas])


@bp.post("")
def criar_tarefa():
    """Valida os dados e grava uma nova tarefa no banco."""
    dados, erro = validar_dados(request.get_json(silent=True))
    if erro:
        return jsonify({"erro": erro}), 400

    banco = get_db()
    resultado = banco.execute(
        "INSERT INTO tarefas (titulo, descricao, status) VALUES (?, ?, ?)",
        (dados["titulo"], dados["descricao"], dados["status"]),
    )
    banco.commit()
    return jsonify(buscar_tarefa(resultado.lastrowid)), 201


@bp.get("/<int:id_tarefa>")
def consultar_tarefa(id_tarefa):
    """Retorna uma tarefa ou informa que o identificador não existe."""
    tarefa = buscar_tarefa(id_tarefa)
    if tarefa is None:
        return jsonify({"erro": "Tarefa não encontrada."}), 404
    return jsonify(tarefa)


@bp.put("/<int:id_tarefa>")
def editar_tarefa(id_tarefa):
    """Atualiza os campos enviados de uma tarefa existente."""
    atual = buscar_tarefa(id_tarefa)
    if atual is None:
        return jsonify({"erro": "Tarefa não encontrada."}), 404

    dados, erro = validar_dados(request.get_json(silent=True), atual)
    if erro:
        return jsonify({"erro": erro}), 400

    banco = get_db()
    banco.execute(
        "UPDATE tarefas SET titulo = ?, descricao = ?, status = ? WHERE id = ?",
        (dados["titulo"], dados["descricao"], dados["status"], id_tarefa),
    )
    banco.commit()
    return jsonify(buscar_tarefa(id_tarefa))


@bp.delete("/<int:id_tarefa>")
def excluir_tarefa(id_tarefa):
    """Remove uma tarefa existente do banco de dados."""
    banco = get_db()
    resultado = banco.execute("DELETE FROM tarefas WHERE id = ?", (id_tarefa,))
    if resultado.rowcount == 0:
        return jsonify({"erro": "Tarefa não encontrada."}), 404

    banco.commit()
    return jsonify({"mensagem": "Tarefa excluída com sucesso."})
