// Usa a API do Flask para carregar e atualizar as tarefas da página.
const API_TAREFAS = "/api/tarefas";
const STATUS_TAREFAS = ["a_fazer", "em_progresso", "concluida"];

const formulario = document.querySelector("#task-form");
const aviso = document.querySelector("#notice");
const botaoSalvar = document.querySelector("#save-task");
const botaoCancelar = document.querySelector("#cancel-edit");
const carregando = document.querySelector("#loading-message");

function elemento(tag, classe, texto) {
  const node = document.createElement(tag);
  if (classe) node.className = classe;
  if (texto !== undefined) node.textContent = texto;
  return node;
}

async function requisicao(url, opcoes = {}) {
  const resposta = await fetch(url, {
    ...opcoes,
    headers: {
      ...(opcoes.body ? { "Content-Type": "application/json" } : {}),
      ...opcoes.headers,
    },
  });
  const dados = resposta.status === 204 ? null : await resposta.json();
  if (!resposta.ok) {
    throw new Error(dados?.erro || "Não foi possível concluir a operação.");
  }
  return dados;
}

function mostrarAviso(mensagem, erro = false) {
  aviso.textContent = mensagem;
  aviso.hidden = false;
  aviso.classList.toggle("error", erro);
}

function limparFormulario() {
  formulario.reset();
  formulario.elements.id.value = "";
  document.querySelector("#form-title").textContent = "Adicionar tarefa";
  botaoSalvar.textContent = "Salvar tarefa";
  botaoCancelar.hidden = true;
}

function criarCartao(tarefa) {
  const cartao = elemento("article", "task-card");
  cartao.append(elemento("h4", "", tarefa.titulo));
  if (tarefa.descricao) {
    cartao.append(elemento("p", "", tarefa.descricao));
  }

  const acoes = elemento("div", "task-actions");
  const editar = elemento("button", "task-action", "Editar");
  editar.type = "button";
  editar.addEventListener("click", () => iniciarEdicao(tarefa));

  const excluir = elemento("button", "task-action delete", "Excluir");
  excluir.type = "button";
  excluir.addEventListener("click", () => excluirTarefa(tarefa));
  acoes.append(editar, excluir);
  cartao.append(acoes);
  return cartao;
}

function desenharTarefas(tarefas) {
  for (const status of STATUS_TAREFAS) {
    const lista = document.querySelector(`[data-task-list="${status}"]`);
    const tarefasDaColuna = tarefas.filter((tarefa) => tarefa.status === status);
    lista.replaceChildren();
    document.querySelector(`#count-${status}`).textContent = tarefasDaColuna.length;

    if (tarefasDaColuna.length === 0) {
      lista.append(elemento("p", "empty-message", "Nenhuma tarefa nesta etapa."));
      continue;
    }

    for (const tarefa of tarefasDaColuna) {
      lista.append(criarCartao(tarefa));
    }
  }
}

async function carregarTarefas() {
  carregando.hidden = false;
  try {
    const tarefas = await requisicao(API_TAREFAS);
    desenharTarefas(tarefas);
  } catch (erro) {
    mostrarAviso(erro.message, true);
  } finally {
    carregando.hidden = true;
  }
}

function iniciarEdicao(tarefa) {
  formulario.elements.id.value = tarefa.id;
  formulario.elements.titulo.value = tarefa.titulo;
  formulario.elements.descricao.value = tarefa.descricao;
  formulario.elements.status.value = tarefa.status;
  document.querySelector("#form-title").textContent = "Editar tarefa";
  botaoSalvar.textContent = "Salvar alterações";
  botaoCancelar.hidden = false;
  aviso.hidden = true;
  document.querySelector("#formulario").scrollIntoView({ behavior: "smooth" });
  formulario.elements.titulo.focus();
}

async function salvarTarefa(evento) {
  evento.preventDefault();
  const id = formulario.elements.id.value;
  const dados = {
    titulo: formulario.elements.titulo.value.trim(),
    descricao: formulario.elements.descricao.value.trim(),
    status: formulario.elements.status.value,
  };

  try {
    await requisicao(id ? `${API_TAREFAS}/${id}` : API_TAREFAS, {
      method: id ? "PUT" : "POST",
      body: JSON.stringify(dados),
    });
    limparFormulario();
    await carregarTarefas();
    mostrarAviso(id ? "Tarefa atualizada." : "Tarefa cadastrada.");
  } catch (erro) {
    mostrarAviso(erro.message, true);
  }
}

async function excluirTarefa(tarefa) {
  if (!window.confirm(`Excluir a tarefa “${tarefa.titulo}”?`)) return;
  try {
    await requisicao(`${API_TAREFAS}/${tarefa.id}`, { method: "DELETE" });
    await carregarTarefas();
    mostrarAviso("Tarefa excluída.");
  } catch (erro) {
    mostrarAviso(erro.message, true);
  }
}

formulario.addEventListener("submit", salvarTarefa);
botaoCancelar.addEventListener("click", () => {
  limparFormulario();
  aviso.hidden = true;
});
document.querySelector("#refresh-tasks").addEventListener("click", carregarTarefas);

carregarTarefas();
