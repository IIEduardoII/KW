# Pesquisa para KW 0.1.0

Consulta: 06/12/2026. Destino solicitado: `IIEduardoII/KW`. Custo adicional permitido: R$ 0,00.

## Resultado

Criar KW como distribuição própria, com uma entrada e módulos carregados conforme a tarefa. Adaptar práticas selecionadas do Matt atual, acrescentar disciplinas de ciclo de desenvolvimento e evitar instalar várias metodologias completas concorrentes. Não se trata de simples troca de nome nem de fork integral.

Não havia uma cópia identificada do pacote histórico de Matt usado anteriormente para comparação arquivo a arquivo. Por isso, o ponto de partida é o upstream atual fixado no registro de fontes; não se afirma quais funcionalidades surgiram exatamente desde aquela instalação.

## Método e cobertura

Pesquisar por função no GitHub e na Web: skills de desenvolvimento/Codex, planejamento, revisão, contexto, segurança, cadeia de fornecimento, browser, acessibilidade, testes avançados, PWA e migração. Deduplicar forks e priorizar a origem. Abrir README, consultar metadados e último commit retornado, fixar leituras em commits e aprofundar arquivos decisivos. Conferir licenças dos materiais adaptados.

Foram examinados 24 repositórios, com READMEs fixados e arquivos específicos listados em [fontes.lock.json](fontes.lock.json). O antigo GSD está arquivado e aponta para um novo repositório, também examinado. Os demais não estavam marcados como arquivados; isso é um sinal limitado, não prova de manutenção, qualidade ou segurança. Datas e commits retornados constam no registro. Repositório sem atividade recente não foi automaticamente descartado.

Não houve execução dos pacotes upstream, benchmark comparativo, auditoria exaustiva de código ou cobertura de todo o GitHub. As decisões abaixo são avaliação de adequação ao KW, não rankings universais. Novos candidatos podem ser incluídos após revisão de licença, compatibilidade e evidência.

## Decisões por candidato

| Origem | Recurso observado | Decisão KW | Motivo/limitação |
| --- | --- | --- | --- |
| [mattpocock/skills](https://github.com/mattpocock/skills) | Implementação, TDD, diagnóstico, domínio, revisão e handoff | Adaptar núcleo selecionado | Base modular alinhada ao objetivo. Não importar toda a coleção nem manter comandos upstream sem suporte |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | Ciclo de vida, segurança, acessibilidade e performance | Adaptar procedimentos selecionados | Ampliar áreas de qualidade sem impor outro orquestrador ou todos os gates originais |
| [obra/superpowers](https://github.com/obra/superpowers) | Metodologia, testes e verificação antes de concluir | Adaptar disciplina de evidência | Não importar hooks, execução por subagentes obrigatória ou pipeline completo |
| [workersio/skills](https://github.com/workersio/skills) | Testes por valor, workload e saúde da suíte | Adaptar seleção e revisão de testes | Evitar testes tautológicos e uso de cobertura como única métrica |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | Regras React/Next e interface | Complemento opcional por stack | Não incorporar regras sem revisar licença e arquivos específicos; não presumir React em todo projeto |
| [trailofbits/skills](https://github.com/trailofbits/skills) | Revisão de segurança, análise estática e testes especializados | Referenciar como opção | Licença raiz CC-BY-SA-4.0; não misturar conteúdo adaptado ao payload MIT. Ferramentas devem ser verificadas separadamente |
| [upstash/context7](https://github.com/upstash/context7) | Documentação específica de versão via CLI/skills ou MCP | Integração opcional | Serviço/backend e autenticação têm condições próprias; não presumir gratuidade ilimitada ou acesso no Cloud |
| [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) | Controle de browser e inspeção | Integração opcional | Runtime, browser, rede e permissões não vêm com Markdown. Preferir runner existente quando suficiente |
| [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec) | Proposta, especificação, design, tarefas e ciclo de mudança | Interoperar se já adotado | Não gerar segunda fonte da verdade nem adicionar outro framework ao núcleo |
| [github/spec-kit](https://github.com/github/spec-kit) | Processos, templates, extensões e especificações | Interoperar se já adotado | Não impor framework e dependências em toda tarefa |
| [openai/plugins](https://github.com/openai/plugins) | Exemplos atuais de plugins e superfícies opcionais | Referência de distribuição futura | Não confundir instalação de plugin local com suporte validado no Cloud |
| [openai/codex-security](https://github.com/openai/codex-security) | Scan, triagem, validação e correção | Opcional, não executar por padrão | Pode exigir autenticação/API/recursos externos. Não atende automaticamente a orçamento zero |
| [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | Análise estática e semântica de skills | Candidato a auditoria externa | Dependências próprias e estágio LLM opcional; não instalar nem certificar o KW sem execução real |
| [mattiasgeniar/offline-first-pwa](https://github.com/mattiasgeniar/offline-first-pwa) | Cache, atualização e testes de PWA | Pesquisa apenas | Licença no caminho raiz consultado não confirmada; não copiar. Regras categóricas de cache não servem a todo dado autenticado |
| [agentskills/agentskills](https://github.com/agentskills/agentskills) | Formato e carregamento progressivo | Usar formato de skill | Não equivale a motor de execução nem prova integração no host |
| [anthropics/skills](https://github.com/anthropics/skills) | Exemplos de estrutura e recursos especializados | Pesquisa de formato | Não importar coleção ampla com dependências irrelevantes |
| [openai/skills](https://github.com/openai/skills) | Catálogo anterior; README avisa depreciação | Não usar como base atual | Seguir referência a OpenAI Plugins; depreciação não significa repositório arquivado |
| [OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files) | Plano, achados e progresso em arquivos; hooks de recuperação | Interoperar se já presente | Não duplicar seus arquivos ou prometer hooks no Cloud. KW mantém checkpoint próprio quando não há mecanismo existente |
| [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done) | README de migração de projeto | Descartar caminho antigo | Repositório arquivado, aponta para GSD Core |
| [open-gsd/gsd-core](https://github.com/open-gsd/gsd-core) | Contexto e execução por fases/subagentes | Alternativa de metodologia, fora do núcleo | Exige setup e outro fluxo completo; não combinar orquestradores automaticamente |
| [gastownhall/beads](https://github.com/gastownhall/beads) | Tarefas com grafo de dependências e persistência Dolt | Adaptador opcional se já usado | Dependências e integração próprias; não instalar CLI/banco nem criar tracker concorrente. Antigo caminho steveyegge redirecionou nos metadados |
| [oraios/serena](https://github.com/oraios/serena) | Navegação e edição semântica por símbolos via MCP | Complemento opcional para bases grandes | Backend/MCP e licença próprios; não embutir no KW nem afirmar desempenho sem benchmark |
| [yamadashy/repomix](https://github.com/yamadashy/repomix) | Empacotamento de contexto, orçamento de tokens e compressão estrutural | Complemento opcional para transferência | Revisar escopo e segredos antes de gerar/enviar pacote. Não carregar repositório inteiro por padrão |
| [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | Avaliações e red teaming de aplicações LLM | Ferramenta opcional; acrescentar procedimento de avaliação no KW | Execuções com provedores podem consumir APIs. Usar fixtures locais por padrão e não afirmar eval real sem execução |

## O que entrou nesta edição

- Roteamento único em português e carregamento progressivo de dez módulos de procedimento mais atribuições.
- Requisitos observáveis, contratos pequenos e tarefas por dependências.
- Implementação por fatias com testes proporcionais e oráculos independentes.
- Reprodução e diagnóstico com hipóteses refutáveis.
- Revisão de comportamento e qualidade, sem alegar independência inexistente.
- Fronteiras de confiança, dependências, proteção de segredos e risco de instruções externas.
- Auditoria de acessibilidade com limites claros e desempenho baseado em medição.
- Procedimentos próprios para PWA offline, sincronização e migrações de dados.
- Checkpoint de retomada confrontado com o código atual.
- Perfil Cloud sem pressupor MCP, Docker, browser ou execução por múltiplos agentes.
- Instalador offline, atualização deliberada com backup e manifesto de integridade.

## O que ficou de fora

Instaladores remotos automáticos, telemetria, memória em serviço externo, loops sem limite, dependência obrigatória de APIs, orquestradores duplicados, autoatualização de prompts durante tarefas e promessas de precisão ou produtividade não medidas. Ausência do recurso no núcleo não significa que o projeto candidato seja ruim.

## Compatibilidade e validação

A documentação oficial descreve skills de repositório em `.agents/skills` e leitura de `AGENTS.md`. O KW fornece ambos e fallback por leitura explícita. Discovery automático, navegador, MCP e comportamento numa aplicação precisam de homologação no ambiente do usuário. Ver [VALIDACAO.md](VALIDACAO.md).

Fontes oficiais de host, consultadas na data acima:
- https://developers.openai.com/codex/skills
- https://developers.openai.com/codex/cloud/environments

Links precisos de commits e hashes de blobs tornam as leituras de origem reproduzíveis; não atestam segurança desses projetos. Licenças completas dos quatro materiais adaptados acompanham a skill.
