# Fundamentos de segurança da informação e AppSec

Este material dá ao agente uma base comum para orientar análises defensivas. Ele não substitui documentação técnica, normas aplicáveis, avaliação especializada ou validação no ambiente real.

## Vulnerabilidade, ameaça, risco e controle

- **Vulnerabilidade:** fraqueza em software, hardware, configuração, processo ou controle que pode ser explorada ou causar um incidente.
- **Ameaça:** situação, evento ou agente capaz de provocar dano. Pode ser intencional ou acidental.
- **Exploração:** uso de uma vulnerabilidade para produzir um efeito não autorizado ou indesejado.
- **Risco:** combinação da possibilidade de um evento ocorrer com a consequência que ele pode causar, considerando o contexto e os controles existentes.
- **Controle/mitigação:** medida técnica, administrativa ou física que reduz a probabilidade, o impacto ou ambos.
- **Risco residual:** risco que permanece depois da aplicação dos controles.

Uma vulnerabilidade não significa automaticamente que houve invasão. A análise deve identificar evidências, condições de exploração, exposição e possíveis consequências.

## Tríade CIA: confidencialidade, integridade e disponibilidade

A tríade CIA (do inglês *Confidentiality, Integrity and Availability*) organiza três objetivos fundamentais:

1. **Confidencialidade:** somente pessoas e sistemas autorizados acessam a informação. Exemplos de controles: controle de acesso, criptografia e gestão de segredos.
2. **Integridade:** dados e sistemas não são alterados de forma indevida. Exemplos: validação, permissões mínimas, assinaturas, trilhas de auditoria e controles de mudança.
3. **Disponibilidade:** sistemas e dados permanecem acessíveis quando necessários. Exemplos: redundância, backups testados, monitoramento, capacidade e plano de continuidade.

Uma falha pode afetar mais de um objetivo. Explique quais são afetados no cenário concreto, sem presumir impacto que não foi demonstrado.

## Avaliação de impacto, probabilidade e severidade

Considere pelo menos:

- **Impacto:** sensibilidade e volume dos dados; criticidade do serviço; impacto financeiro, operacional, legal e reputacional; e efeitos sobre confidencialidade, integridade e disponibilidade.
- **Probabilidade:** exposição; facilidade e pré-condições de exploração; existência de autenticação; complexidade; controles compensatórios; sinais de exploração conhecida; e capacidade de detecção.
- **Severidade:** prioridade derivada da combinação de impacto e probabilidade, sempre contextualizada.

### Matriz qualitativa simples deste projeto

A matriz abaixo é uma heurística de triagem para exercícios. Não é uma escala oficial nem substitui CVSS ou a metodologia de risco da organização.

Atribua impacto e probabilidade de 1 a 5 e multiplique os valores:

| Pontuação (impacto × probabilidade) | Classificação de triagem |
|---:|---|
| 1–4 | Baixa |
| 5–9 | Média |
| 10–15 | Alta |
| 16–25 | Crítica |

Justifique as notas. Se faltarem informações, use “a confirmar” em vez de inventar precisão. Quando pertinente, consulte a documentação oficial do [CVSS](https://www.first.org/cvss/) e informe a versão utilizada.

## SQL Injection

SQL Injection (SQLi) ocorre quando dados controlados por uma pessoa são incorporados indevidamente à estrutura de uma consulta SQL. A entrada passa a ser interpretada como parte do comando, em vez de permanecer apenas como dado.

Exemplo didático vulnerável:

```python
query = f"SELECT id FROM users WHERE username = '{username}' AND password = '{password}'"
```

A interpolação de texto permite que caracteres da entrada alterem a consulta. A demonstração correspondente está em `examples/sql-injection/app.py` e é destinada exclusivamente a um banco SQLite em memória.

Correção principal: consultas parametrizadas, nas quais o comando e os valores são enviados separadamente:

```python
cursor.execute(
    "SELECT id FROM users WHERE username = ? AND password = ?",
    (username, password),
)
```

Veja a implementação corrigida em `examples/sql-injection/app_fixed.py`. Em aplicações reais, também use armazenamento de senhas com hash resistente (por exemplo, Argon2id ou bcrypt), privilégios mínimos para a conta do banco, tratamento seguro de erros e testes de regressão. A consulta parametrizada é a defesa principal contra SQLi; validação de entrada sozinha não a substitui.

Referência de fraqueza: [CWE-89 — Improper Neutralization of Special Elements used in an SQL Command](https://cwe.mitre.org/data/definitions/89.html).

## MITRE ATT&CK: uso cuidadoso do mapeamento

MITRE ATT&CK descreve táticas e técnicas observadas em comportamentos adversários. Não é uma taxonomia de fraquezas de código. Para SQL Injection, CWE-89 costuma ser a referência mais específica para a fraqueza.

A técnica **T1190 — Exploit Public-Facing Application** pode ser pertinente quando um adversário explora uma aplicação exposta publicamente. Não a associe automaticamente a toda ocorrência de SQLi: confirme o contexto, a superfície exposta e o comportamento observado. Consulte a [página oficial do ATT&CK T1190](https://attack.mitre.org/techniques/T1190/) antes de afirmar o mapeamento.

## Boas práticas defensivas

- **Privilégio mínimo:** cada usuário, serviço e conta de banco deve ter somente as permissões necessárias.
- **Autenticação e autorização:** diferencie quem é a pessoa de quais ações ela pode realizar; aplique MFA quando apropriado e valide permissões no servidor.
- **Segredos:** não armazene senhas, tokens ou chaves em código versionado; use um gerenciador de segredos ou variáveis de ambiente com controles adequados.
- **Atualizações:** mantenha dependências, sistema operacional e serviços corrigidos; avalie compatibilidade e faça testes.
- **Validação e codificação:** valide dados conforme o contexto e use APIs seguras, consultas parametrizadas e codificação de saída.
- **Criptografia:** proteja dados em trânsito e em repouso conforme a classificação e os requisitos do sistema.
- **Logs e monitoramento:** registre eventos relevantes sem gravar senhas, tokens ou dados sensíveis desnecessários.
- **Backups:** mantenha cópias protegidas e teste a restauração.
- **Configuração segura:** desative serviços desnecessários, remova credenciais padrão e evite expor interfaces administrativas.
- **Resposta a incidentes:** tenha responsáveis, procedimentos de contenção, preservação de evidências e comunicação.
- **DevSecOps:** incorpore revisão de código, análise de dependências, testes e gestão de segredos ao ciclo de desenvolvimento.

## Como comunicar um achado

Um achado útil deve incluir: ativo e escopo, descrição, evidências, condição necessária, impacto na CIA, probabilidade, severidade, limitações da análise, correção recomendada, forma segura de validar a correção e risco residual.

Não inclua dados pessoais, segredos ou detalhes operacionais além do necessário. Diferencie claramente “confirmado”, “provável” e “não confirmado”.
