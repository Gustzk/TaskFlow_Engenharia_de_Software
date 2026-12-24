# Requisitos iniciais do TaskFlow

## Contexto e usuário

O TaskFlow ajuda uma equipe de logística a registrar tarefas e acompanhar o andamento do trabalho. O usuário principal é um integrante da equipe que precisa consultar e atualizar as atividades.

## Escopo inicial

A primeira versão permite criar, consultar, editar e excluir tarefas. Cada tarefa tem título, descrição e status. Os registros ficam armazenados em SQLite.

## Dados de uma tarefa

| Campo | Regra |
|---|---|
| `id` | Identificador numérico gerado pelo banco de dados. |
| `titulo` | Obrigatório; espaços nas extremidades são removidos; deve conter de 1 a 100 caracteres. |
| `descricao` | Opcional; pode conter até 500 caracteres. |
| `status` | Obrigatório; aceita `a_fazer`, `em_progresso` ou `concluida`. O valor inicial é `a_fazer`. |

## Requisitos funcionais

- **RF01 — Criar tarefa:** o usuário informa título e, se quiser, descrição. A tarefa começa com status `a_fazer`.
- **RF02 — Consultar tarefas:** o sistema apresenta as tarefas cadastradas e seus status.
- **RF03 — Editar tarefa:** o usuário pode alterar título, descrição e status de uma tarefa existente.
- **RF04 — Excluir tarefa:** o usuário pode remover uma tarefa cadastrada.
- **RF05 — Validar dados:** o sistema rejeita título vazio ou maior que 100 caracteres e descrição maior que 500 caracteres.

## Regras de negócio

1. O título é obrigatório e deve ser salvo sem espaços extras no início ou no fim.
2. A descrição pode ficar vazia.
3. O status deve corresponder a uma das três opções definidas.
4. Uma alteração ou exclusão deve afetar apenas a tarefa identificada pelo seu `id`.
5. As tarefas devem continuar disponíveis após reiniciar a aplicação, usando o banco SQLite.

## Requisitos de qualidade

- As entradas devem ser validadas antes de alterar o banco de dados.
- Os testes automatizados devem cobrir as operações principais e a validação do título.
- O GitHub Actions deve executar os testes e a verificação de qualidade com Ruff.
- A interface deve apresentar os rótulos em português e permitir uso em telas menores.

## Critérios de aceite da primeira versão

- É possível criar uma tarefa válida e encontrá-la na lista.
- É possível editar título, descrição e status e visualizar os valores atualizados.
- É possível excluir uma tarefa e confirmar que ela saiu da lista.
- O sistema não aceita título vazio nem dados acima dos limites definidos.
- As três opções de status podem ser salvas e exibidas.

## Mudança de escopo prevista

Depois da entrega da primeira versão, será adicionada uma prioridade (`normal` ou `alta`) e um filtro para localizar tarefas de alta prioridade. A equipe de logística poderá separar atividades críticas com mais rapidez. Quando a mudança começar, será criada uma nova tarefa no Kanban, implementada em um commit próprio e explicada no README.
