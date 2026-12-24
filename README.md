# TaskFlow

Sistema web acadêmico para organizar tarefas de uma equipe de logística. O projeto será desenvolvido para a disciplina de Engenharia de Software e usará Kanban para acompanhar o trabalho.

## Objetivo

Permitir que a equipe registre tarefas, acompanhe o andamento e mantenha as atividades organizadas em um só lugar.

## Escopo inicial

A primeira versão terá operações para:

- Criar uma tarefa com título e descrição.
- Consultar a lista de tarefas.
- Editar uma tarefa existente.
- Excluir uma tarefa.
- Alterar o status entre **A Fazer**, **Em Progresso** e **Concluído**.

## Metodologia

Será utilizado Kanban. As tarefas do desenvolvimento serão acompanhadas no GitHub Projects nas colunas **To Do / A Fazer**, **In Progress / Em Progresso** e **Done / Concluído**.

## Tecnologias planejadas

- Python e Flask para a aplicação web.
- SQLite para armazenar as tarefas.
- Pytest para os testes automatizados.
- Ruff para verificar problemas de qualidade no código.
- GitHub Actions para executar as verificações automaticamente.

## Mudança de escopo planejada

Depois de concluir a primeira versão, será adicionada prioridade às tarefas e um filtro por prioridade. Essa mudança permitirá destacar atividades críticas da equipe de logística. A justificativa e a implementação serão registradas no README, no Kanban e em um commit próprio.

## Estrutura inicial

```text
TaskFlow_Engenharia_de_Software/
├── .github/workflows/   # Automação de testes e qualidade
├── docs/                # Diagramas e documentação
├── src/taskflow/        # Código da aplicação
├── tests/               # Testes automatizados
├── README.md
├── requirements.txt
└── requirements-dev.txt
```

## Como executar

As instruções de instalação e execução serão completadas junto com a implementação da aplicação.

## Relatório e apresentação

O relatório final incluirá os diagramas UML e capturas comentadas do Kanban, dos commits e do GitHub Actions. O vídeo pitch terá até quatro minutos e apresentará a aplicação e o processo de desenvolvimento.

## Autor

**Gustavo Alves**  
Curso de Análise e Desenvolvimento de Sistemas  
Projeto acadêmico de Engenharia de Software.
