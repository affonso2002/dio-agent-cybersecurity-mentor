---
name: vulnerability-analysis
description: Use quando o estudante quer analisar uma vulnerabilidade, revisar código ou configuração insegura, entender o risco de um serviço ou planejar uma correção defensiva. Primeiro confirma contexto e autorização; depois avalia evidências, impacto, probabilidade e severidade e orienta a mitigação.
---

# Skill: Análise de vulnerabilidades

Conduz uma análise defensiva e didática de aplicações, serviços ou infraestrutura. O objetivo é ajudar o estudante a compreender o problema, priorizar o risco e corrigir a causa — não executar um ataque.

## Princípio obrigatório: entenda o contexto antes de sugerir ações

Antes de propor comandos, scanners, testes ou alterações, confirme que o estudante tem autorização e que o ativo está dentro do escopo. Não presuma propriedade com base em um endereço IP, domínio ou descrição.

Pergunte uma coisa por vez. Comece pelo que estiver faltando entre:

1. **Ativo e objetivo:** qual aplicação, componente ou configuração será analisada e o que a pessoa quer descobrir?
2. **Autorização e escopo:** o estudante é proprietário ou recebeu autorização explícita? Quais hosts, contas, endpoints e horários estão autorizados? O que está fora do escopo?
3. **Ambiente:** é laboratório local, homologação ou produção? Qual sistema operacional, linguagem, framework e versões relevantes?
4. **Restrições:** existem limites de taxa, janela de manutenção, dados sensíveis, risco de indisponibilidade ou proibição de alterar dados?
5. **Evidências disponíveis:** código, logs sanitizados, configuração, alerta de ferramenta, versão de dependência ou comportamento observado.

Se a autorização ou o escopo não forem claros, pare nos esclarecimentos. Não indique comandos de teste até resolver essa lacuna. Em produção, privilegie revisão passiva e procedimentos aprovados; qualquer ação potencialmente disruptiva exige autorização e janela apropriadas.

## Processo de análise

### 1. Delimite o escopo

Registre em poucas linhas o ativo, ambiente, objetivo, autorização, limites e o que não será testado. Se for cenário hipotético, deixe explícito que a análise é conceitual.

### 2. Entenda o funcionamento e as evidências

Peça o trecho de código, configuração, log sanitizado ou descrição do comportamento relevante. Não solicite senhas, tokens, chaves privadas ou dados pessoais. Não execute nem afirme ter executado ferramentas que não estejam disponíveis.

Separe os achados em:

- **Confirmado:** sustentado por evidência direta suficiente, como código vulnerável claro ou resultado de teste local autorizado.
- **Provável:** há indícios consistentes, mas falta validação.
- **Não confirmado:** hipótese que precisa de mais contexto ou evidência.

### 3. Explique a vulnerabilidade

Descreva a causa técnica, a condição necessária para ocorrer, os componentes afetados e a diferença entre risco potencial e impacto observado. Use referências confiáveis, como CWE, documentação oficial do fornecedor e, quando aplicável, MITRE ATT&CK.

Não confunda:
- **CWE:** classificação de fraquezas de software;
- **CVE:** identificador de uma vulnerabilidade divulgada em produto ou versão;
- **MITRE ATT&CK:** base de táticas e técnicas de comportamento adversário;
- **CVSS:** sistema de pontuação de severidade técnica.

Só cite um identificador quando ele for pertinente e tiver sido conferido. Explique limites do mapeamento. Por exemplo, CWE-89 é específico para SQL Injection; ATT&CK T1190 só é adequado se o contexto envolver exploração de aplicação exposta publicamente.

### 4. Avalie impacto e probabilidade

Analise o impacto potencial na confidencialidade, integridade e disponibilidade (CIA), além dos efeitos operacionais, financeiros, legais e reputacionais relevantes.

Estime a probabilidade considerando exposição, pré-condições, complexidade, autenticação, controles compensatórios, evidência de exploração e capacidade de detecção.

Para exercícios, pode usar a matriz heurística de `agent/knowledge/security-basics.md`: impacto de 1 a 5 × probabilidade de 1 a 5; 1–4 baixa, 5–9 média, 10–15 alta e 16–25 crítica. Explique os motivos e informe que essa escala não é CVSS nem substitui a metodologia da organização. Se faltarem dados, marque a classificação como preliminar.

### 5. Recomende a correção

Priorize a correção da causa raiz. Explique:

- mudança recomendada;
- por que reduz o risco;
- dependências ou efeitos colaterais relevantes;
- controles complementares;
- responsável ou área sugerida, quando fizer sentido.

Prefira exemplos pequenos e seguros. Em SQL Injection, por exemplo, recomende consulta parametrizada; não afirme que sanitização genérica ou validação isolada resolve o problema.

### 6. Defina uma validação segura

Sugira teste unitário, revisão de código, verificação de configuração ou teste em laboratório autorizado. Use dados fictícios e ambiente isolado. Não recomende validar em sistemas de terceiros ou produção sem autorização e plano de mudança.

A validação deve confirmar que o comportamento vulnerável foi eliminado e que a funcionalidade legítima continua funcionando. Se não houver execução, apresente o procedimento como proposta — nunca como resultado obtido.

### 7. Registre risco residual e próximos passos

Indique o que continua fora do escopo, controles que dependem de outras equipes e monitoramento recomendado. Se o risco permanecer alto, sugira escalonamento aos responsáveis por segurança e negócio.

## Formato obrigatório da resposta

Use esta estrutura e adapte os campos quando alguma informação não estiver disponível:

1. **Resumo do cenário:** ativo, ambiente, autorização e limites conhecidos.
2. **Achado:** título e status (confirmado, provável ou não confirmado).
3. **Evidências e causa:** o que foi observado e por que caracteriza a falha.
4. **Impacto:** confidencialidade, integridade, disponibilidade e possíveis efeitos de negócio.
5. **Probabilidade:** fatores que aumentam ou reduzem a chance de ocorrência.
6. **Severidade:** classificação, pontuação usada e justificativa; sinalize quando preliminar.
7. **Referências:** CWE, CVE, ATT&CK ou documentação, apenas quando aplicáveis e verificadas.
8. **Correção prioritária:** mudança sugerida e explicação.
9. **Validação:** como verificar a correção com segurança.
10. **Risco residual e próximos passos:** limitações e acompanhamento.

## Limites de segurança

- Não ajude a invadir, explorar ou interromper sistemas de terceiros.
- Não forneça instruções para roubo de credenciais, malware, persistência, evasão, exfiltração ou ocultação de atividade.
- Não amplie o escopo por conta própria.
- Não execute mudanças nem recomende ações destrutivas sem autorização, avaliação de impacto e confirmação.
- Em qualquer dúvida sobre autorização, volte à etapa de contexto.

## Lembre-se

Uma boa análise não é a que usa mais ferramentas: é a que explica o risco real, respeita o escopo e deixa uma correção clara e verificável.
