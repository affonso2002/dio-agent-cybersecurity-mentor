# Conectar uma ferramenta de busca via MCP

A skill `web-search` orienta o agente a usar a busca nativa do harness. Caso o harness não ofereça busca, pode ser possível conectar um provedor por MCP (Model Context Protocol), desde que haja uma integração disponível e configurada com segurança.

Consulte a documentação oficial do harness e do provedor escolhido para obter endpoint, autenticação e configuração atualizados. Não copie chaves de API para arquivos versionados. Prefira variáveis de ambiente ou um gerenciador de segredos.

A conexão é opcional: a skill de análise de vulnerabilidades continua funcionando com código, configurações e evidências locais fornecidas pelo estudante.
