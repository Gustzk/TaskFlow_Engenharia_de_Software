"""Testa as operações e validações da API de tarefas."""


def criar_tarefa(cliente, titulo="Separar pedidos", descricao="Turno da manhã"):
    """Cria uma tarefa padrão para reutilizar nos testes."""
    return cliente.post(
        "/api/tarefas",
        json={"titulo": titulo, "descricao": descricao, "status": "a_fazer"},
    )


def test_pagina_inicial_abre_o_quadro(cliente):
    resposta = cliente.get("/")

    assert resposta.status_code == 200
    assert b"Quadro de tarefas" in resposta.data


def test_criar_tarefa_salva_os_campos_enviados(cliente):
    resposta = criar_tarefa(cliente)

    assert resposta.status_code == 201
    assert resposta.json["titulo"] == "Separar pedidos"
    assert resposta.json["descricao"] == "Turno da manhã"
    assert resposta.json["status"] == "a_fazer"


def test_listar_tarefas_mostra_as_mais_novas_primeiro(cliente):
    criar_tarefa(cliente, "Primeira tarefa")
    criar_tarefa(cliente, "Segunda tarefa")

    resposta = cliente.get("/api/tarefas")

    assert resposta.status_code == 200
    assert [tarefa["titulo"] for tarefa in resposta.json] == [
        "Segunda tarefa",
        "Primeira tarefa",
    ]


def test_consultar_tarefa_retorna_404_quando_nao_existe(cliente):
    resposta = cliente.get("/api/tarefas/999")

    assert resposta.status_code == 404
    assert "erro" in resposta.json


def test_editar_tarefa_atualiza_titulo_e_status(cliente):
    criada = criar_tarefa(cliente)

    resposta = cliente.put(
        f"/api/tarefas/{criada.json['id']}",
        json={"titulo": "Separar pedidos urgentes", "status": "em_progresso"},
    )

    assert resposta.status_code == 200
    assert resposta.json["titulo"] == "Separar pedidos urgentes"
    assert resposta.json["descricao"] == "Turno da manhã"
    assert resposta.json["status"] == "em_progresso"


def test_editar_tarefa_inexistente_retorna_404(cliente):
    resposta = cliente.put("/api/tarefas/999", json={"titulo": "Alteração"})

    assert resposta.status_code == 404


def test_excluir_tarefa_remove_o_registro(cliente):
    criada = criar_tarefa(cliente)
    id_tarefa = criada.json["id"]

    resposta = cliente.delete(f"/api/tarefas/{id_tarefa}")

    assert resposta.status_code == 200
    assert cliente.get(f"/api/tarefas/{id_tarefa}").status_code == 404


def test_excluir_tarefa_inexistente_retorna_404(cliente):
    resposta = cliente.delete("/api/tarefas/999")

    assert resposta.status_code == 404


def test_nao_cria_tarefa_com_titulo_vazio(cliente):
    resposta = cliente.post(
        "/api/tarefas",
        json={"titulo": "   ", "descricao": "", "status": "a_fazer"},
    )

    assert resposta.status_code == 400
    assert "erro" in resposta.json


def test_nao_cria_tarefa_com_status_invalido(cliente):
    resposta = cliente.post(
        "/api/tarefas",
        json={"titulo": "Conferir estoque", "status": "parada"},
    )

    assert resposta.status_code == 400


def test_nao_cria_tarefa_com_titulo_acima_do_limite(cliente):
    resposta = cliente.post(
        "/api/tarefas",
        json={"titulo": "x" * 101, "descricao": "", "status": "a_fazer"},
    )

    assert resposta.status_code == 400


def test_nao_cria_tarefa_com_descricao_acima_do_limite(cliente):
    resposta = cliente.post(
        "/api/tarefas",
        json={"titulo": "Conferir estoque", "descricao": "x" * 501},
    )

    assert resposta.status_code == 400


def test_rejeita_requisicao_sem_json(cliente):
    resposta = cliente.post("/api/tarefas", data="texto sem JSON")

    assert resposta.status_code == 400
    assert "erro" in resposta.json
