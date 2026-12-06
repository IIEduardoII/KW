# Origens, atribuições e limites

KW 0.2.0 é uma edição adaptada e curada para Eduardo Camilo, com implementação própria em português e uso pretendido no Codex Cloud. Não é produto oficial dos autores abaixo, não implica endosso e não é cópia integral de suas coleções.

O protocolo de recursos, o inventário executável e os módulos de design e implantação/operação acrescentados na edição 0.2.0 são implementações KW. Orientações de host e implantação foram conferidas em documentação oficial; nenhuma ferramenta de terceiro foi incorporada automaticamente.

## Práticas adaptadas sob MIT

| Origem | Contribuição ao KW | Aviso preservado |
| --- | --- | --- |
| [Matt Pocock](https://github.com/mattpocock/skills) | Alinhamento, módulos com contratos pequenos, implementação incremental, diagnóstico, duas perspectivas de revisão e passagem de contexto | [MIT — Matt Pocock](../licenses/Matt-Pocock.txt) |
| [Addy Osmani](https://github.com/addyosmani/agent-skills) | Ciclo de desenvolvimento, segurança, acessibilidade e medição | [MIT — Addy Osmani](../licenses/Addy-Osmani.txt) |
| [Jesse Vincent / Superpowers](https://github.com/obra/superpowers) | Disciplina de verificação antes de declarar conclusão | [MIT — Superpowers](../licenses/Superpowers.txt) |
| [workers.io](https://github.com/workersio/skills) | Seleção de testes por valor, risco e saúde da suíte | [MIT — workers.io](../licenses/workers-io.txt) |

O KW adapta procedimentos, roteamento e limites ao ambiente; não preserva nomes, comandos, hooks ou integrações upstream como funcionalidades garantidas. As diferenças incluem execução sequencial por padrão, perguntas somente bloqueadoras, custo adicional zero e verificações proporcionais ao impacto.

## Material apenas pesquisado

Vercel, Trail of Bits, Context7, Playwright MCP, OpenSpec, Spec Kit, OpenAI Plugins, Codex Security, SkillSpector, projetos de PWA, Anthropic Skills e o padrão Agent Skills foram examinados como candidatos ou referências de formato. Seus pacotes, scripts, regras e serviços não são distribuídos por este payload. Links não concedem licença de redistribuição nem instalam ferramentas.

Trail of Bits usa CC-BY-SA-4.0 na licença raiz inspecionada; seu conteúdo não foi incorporado como adaptação MIT. A licença raiz de um candidato PWA não foi confirmada no caminho consultado, por isso suas instruções não foram copiadas. O módulo PWA/dados do KW é procedimento próprio.

A pesquisa detalhada e os commits/arquivos inspecionados estão em `docs/` no repositório de origem [IIEduardoII/KW](https://github.com/IIEduardoII/KW). Os avisos necessários acompanham esta skill também quando instalada isoladamente.
