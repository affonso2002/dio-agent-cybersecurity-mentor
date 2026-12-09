# Skill: Análise de vulnerabilidades

A skill `vulnerability-analysis` especializa o DIO Agent para atuar como mentor de cibersegurança defensiva e Application Security (AppSec).

## O que ela faz

Em vez de entregar comandos ou conclusões imediatamente, a skill conduz uma conversa estruturada. Primeiro entende o ativo, o ambiente, a autorização e os limites. Depois analisa evidências, explica a vulnerabilidade, avalia impacto e probabilidade, estima severidade e orienta uma correção que possa ser validada com segurança.

## Por que foi criada

Uma análise de segurança sem contexto pode gerar falsos positivos, recomendações inadequadas ou testes fora de autorização. O processo prioriza perguntas, evidências e mitigação antes de qualquer ação.

## Etapas

1. Confirmar objetivo, ativo, autorização e escopo.
2. Coletar código, configuração ou evidências sem expor segredos.
3. Distinguir achados confirmados de hipóteses.
4. Avaliar impacto na confidencialidade, integridade e disponibilidade.
5. Estimar probabilidade e severidade com justificativa.
6. Recomendar correção da causa raiz.
7. Definir validação segura e registrar risco residual.

## Formato do resultado

A skill usa um relatório consistente com resumo do cenário, achado, evidências, impacto, probabilidade, severidade, referências, correção, validação e risco residual. A escala numérica incluída no projeto é uma heurística didática, não uma metodologia oficial nem uma nota CVSS.

## Limites

A skill é defensiva e educacional. Os testes devem ocorrer apenas em sistemas próprios ou com autorização explícita, preferencialmente em laboratório. A skill não orienta invasões, roubo de credenciais, malware, persistência, evasão ou exfiltração.

## Arquivos relacionados

- `SKILL.md`: roteiro seguido pelo agente.
- `../../agent/knowledge/security-basics.md`: conceitos e referências de apoio.
- `../../examples/sql-injection/`: exercício local para comparar uma consulta vulnerável com uma parametrizada.
