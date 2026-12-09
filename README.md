# Skills do DIO Agent

Uma **skill** é um guia passo a passo que ensina o agente a conduzir uma tarefa específica. O estudante conversa naturalmente; o agente identifica a necessidade e aplica o processo adequado.

Cada skill fica em uma pasta dentro de `skills/`, com um arquivo `SKILL.md`. O registro no `AGENTS.md` informa ao agente quando usar cada uma.

## Skills disponíveis

- `vulnerability-analysis`: conduz análise defensiva de vulnerabilidades, do contexto e autorização à correção e validação.
- `study-plan`: organiza o que estudar, em que ordem e em quanto tempo.
- `unblock-challenge`: ajuda a destravar desafios sem retirar do estudante o aprendizado.
- `explain-concept`: explica conceitos de tecnologia de forma didática.
- `web-search`: pesquisa informações atuais e responde com fontes.
- `portfolio-review`: revisa portfólio e GitHub.
- `ai-builder-path`: ajuda a escolher o próximo passo na Carreira AI Builder.

## Como criar uma nova skill

1. Crie uma pasta com nome curto em inglês dentro de `skills/`.
2. Adicione `SKILL.md` com os campos `name` e `description` no cabeçalho YAML.
3. Escreva um processo claro, com etapas e limites.
4. Registre a skill na tabela de `AGENTS.md` e na seção de skills do `README.md`.
5. Confira se todos os caminhos citados existem e teste a skill com cenários apropriados.
