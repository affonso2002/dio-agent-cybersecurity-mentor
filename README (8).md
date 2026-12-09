# DIO Agent — Mentor de Cibersegurança

> Especialização educacional do DIO Agent para análise defensiva de vulnerabilidades, avaliação de riscos e orientação de correções.

Este projeto parte do [DIO Agent original](https://github.com/digitalinnovationone/dio-agent) e acrescenta uma especialização em cibersegurança usando arquivos Markdown: uma skill, uma base de conhecimento e ajustes de persona e instruções. **Nenhum modelo é treinado ou alterado.** O comportamento é orientado pelos arquivos lidos pelo harness.

## Objetivo da especialização

Transformar o DIO Agent em um mentor de AppSec que não responde com comandos genéricos antes de entender o cenário. Ele começa perguntando sobre o ativo, a autorização, o escopo e o ambiente; analisa evidências; avalia impacto, probabilidade e severidade; e orienta a correção e sua validação.

A especialização foi escolhida porque uma análise de segurança responsável precisa considerar contexto e autorização. Uma mesma falha pode ter consequências diferentes conforme a exposição, os dados envolvidos, os controles existentes e a criticidade do serviço.

## O que foi criado e alterado

| Caminho | Alteração | Finalidade |
|---|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Criado | Define o processo de análise, avaliação de risco, correção e validação. |
| `skills/vulnerability-analysis/README.md` | Criado | Explica a skill para pessoas. |
| `agent/knowledge/security-basics.md` | Criado | Reúne vulnerabilidade, ameaça, risco, CIA, SQL Injection e boas práticas defensivas. |
| `agent/persona.md` | Alterado | Acrescenta postura de mentor de AppSec, orientada por evidências e segurança. |
| `AGENTS.md` | Alterado | Registra a nova skill, o conhecimento e os limites de segurança. |
| `README.md` | Alterado | Documenta a especialização, configuração, execução e exercício. |
| `skills/README.md` | Atualizado | Inclui a skill na documentação de skills. |
| `examples/sql-injection/` | Criado | Oferece um exercício local com consulta vulnerável e versão corrigida. |

As seis skills educacionais do repositório-base permanecem disponíveis em `skills/`, com seus gatilhos e objetivos preservados.

## Estrutura do projeto

```text
dio-agent-cybersecurity-mentor/
├── AGENTS.md
├── CLAUDE.md
├── README.md
├── SECURITY.md
├── agent/
│   ├── persona.md
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md
├── docs/
│   ├── glossary.md
│   └── youcom-mcp.md
├── examples/
│   └── sql-injection/
│       ├── app.py
│       ├── app_fixed.py
│       └── tests/
│           └── test_sql_injection.py
└── skills/
    ├── vulnerability-analysis/
    │   ├── SKILL.md
    │   └── README.md
    └── ... (skills originais do DIO Agent)
```

## Como executar no Hermes

1. Instale o Hermes seguindo a [documentação oficial](https://hermes-agent.nousresearch.com/docs). As instruções de instalação podem mudar; use sempre o procedimento atualizado da documentação.
2. Baixe este repositório ou extraia o ZIP e abra a pasta `dio-agent-cybersecurity-mentor` no VS Code.
3. Abra o terminal integrado do VS Code **dentro da pasta do projeto**, no mesmo nível do arquivo `AGENTS.md`.
4. Inicie o Hermes com o comando de execução indicado na documentação instalada. No fluxo apresentado na aula, o comando é `hermes`.
5. Converse com o agente. O harness deve carregar as instruções do `AGENTS.md`; em uma análise de segurança, a skill `vulnerability-analysis` orienta o processo.

> Importante: iniciar o Hermes em outra pasta pode impedir que ele encontre os arquivos do projeto. Confira o diretório atual antes de iniciar.

## Exercício local: SQL Injection

O diretório `examples/sql-injection/` contém dois exemplos pequenos com SQLite em memória:

- `app.py`: demonstra uma consulta vulnerável que concatena os dados informados.
- `app_fixed.py`: usa parâmetros SQL para manter os valores separados da instrução.

Os exemplos não iniciam servidor, não acessam a rede e não usam dados reais. São destinados exclusivamente ao aprendizado local.

### Executar os testes

Requer Python 3.9 ou superior. Na raiz do projeto, execute:

```bash
python -m unittest discover -s examples/sql-injection/tests -v
```

Os testes comparam o comportamento da consulta vulnerável com o da consulta parametrizada, incluindo um caso de entrada maliciosa simulada em banco SQLite temporário/em memória.

### Conversar com o agente sobre o exemplo

Com o Hermes aberto na pasta do projeto, use um pedido como:

```text
Analise o arquivo examples/sql-injection/app.py como um exercício de AppSec.
Antes de sugerir qualquer ação, confirme o contexto e deixe claro que o teste é apenas local.
Explique a causa da vulnerabilidade, o possível impacto na confidencialidade,
integridade e disponibilidade, avalie a probabilidade e a severidade,
indique uma referência CWE e explique quando MITRE ATT&CK T1190 seria aplicável.
Depois, compare a correção com examples/sql-injection/app_fixed.py e proponha
como validar que a falha foi mitigada sem acessar nenhum sistema externo.
```

O mapeamento ATT&CK deve ser contextual: CWE-89 é a classificação específica para a fraqueza de SQL Injection. T1190 refere-se à exploração de aplicações expostas publicamente e só deve ser citado quando essa condição fizer parte do cenário.

## Cenário para testar as perguntas de contexto

Experimente também:

```text
Tenho um servidor Ubuntu de laboratório que está exposto à internet e quero avaliar sua segurança.
Como você começaria?
```

O comportamento esperado é o agente perguntar sobre propriedade/autorização, escopo, ambiente, objetivo e restrições antes de sugerir comandos. Não use servidores de terceiros. Para uma avaliação real, limite o trabalho aos ativos formalmente autorizados.

## Formato de análise esperado

A skill orienta o agente a responder com:

1. resumo do cenário e escopo;
2. achado e nível de confirmação;
3. evidências e causa;
4. impacto na confidencialidade, integridade e disponibilidade;
5. probabilidade e justificativa;
6. severidade e método utilizado;
7. referências pertinentes;
8. correção prioritária;
9. validação segura;
10. risco residual e próximos passos.

A escala 1–5 × 1–5 documentada no conhecimento é uma heurística didática deste projeto, não uma nota CVSS nem uma metodologia oficial. O agente deve justificar cada classificação e indicar quando a avaliação for preliminar.

## Evidências para a entrega

Para enriquecer o repositório, registre evidências reais da sua execução:

- captura da análise do `app.py`;
- captura da recomendação de consulta parametrizada;
- captura dos testes passando após a correção;
- captura do agente perguntando sobre contexto e autorização no cenário do servidor de laboratório.

Não inclua tokens, senhas, endereços privados ou dados pessoais nos prints. As imagens devem mostrar resultados que você realmente executou; este repositório não declara que uma conversa com Hermes foi realizada.

## Segurança e escopo

Este material é educacional e defensivo. Faça análises somente em ambientes próprios ou com autorização explícita. Leia também [`SECURITY.md`](SECURITY.md).

## Créditos

Projeto derivado do repositório público [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent), com uma especialização independente para fins educacionais. Este trabalho não é uma versão oficial nem uma publicação em nome da DIO.
