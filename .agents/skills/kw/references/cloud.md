# Uso no Codex Cloud

1. Confirmar repositório, branch e diretório selecionados. A entrada neste projeto é `.agents/skills/kw/SKILL.md`.
2. Conferir descoberta de KW na sessão. Formato compatível com documentação de skills de repositório não comprova descoberta em toda versão do Cloud.
3. Se não for descoberto, pedir: `Leia .agents/skills/kw/SKILL.md e use o KW nesta tarefa.` Isso é leitura explícita, não prova de instalação nativa. O `AGENTS.md` deste repositório aponta para essa entrada.
4. Descobrir ferramentas reais: Docker CLI não garante daemon; terminal não garante browser; skill não cria MCP nem acesso a outro agente.
5. Preferir dependências fixadas e checks locais. Não depender de downloads durante execução. Preparar setup reproduzível e identificar rede necessária quando pertinente.
6. Não presumir que segredos do setup estarão acessíveis ao agente. Não imprimir ambiente completo para diagnosticar acesso.
7. Versionar código, evidência e estado. Cache de container não substitui arquivos persistidos no projeto.
8. Aplicar `recursos.md` para dimensionar lotes, preservar contexto e lidar com ferramentas indisponíveis. Executar o inventário com `python3 .agents/skills/kw/scripts/preflight.py --project .` neste repositório. Em outro projeto, resolver o caminho relativo à skill instalada.
9. Para o pacote KW, usar `python3 scripts/validate.py`, `python3 scripts/test_install.py` e `python3 scripts/test_preflight.py`. Esses checks não testam descoberta do host nem o aplicativo do usuário. Não gerar bytecode dentro do payload versionado; usar `PYTHONDONTWRITEBYTECODE=1` ao importar seus scripts durante testes.

## Distribuir a outro projeto

Do checkout KW, executar `python3 scripts/install.py /caminho/do/projeto`. O instalador copia somente a skill para `.agents/skills/kw`, sem editar `AGENTS.md`, instalar dependências ou acessar rede. Instalação existente deve ser comparada; atualização deliberada usa `--replace-with-backup`. Conferir e versionar no destino.

Instalação por projeto não cria configuração global entre containers. Para vários projetos Cloud, instalar/versionar em cada um ou usar distribuição suportada e verificada pelo ambiente.

## Integrações opcionais

Context7, Playwright e scanners exigem ferramenta real, versão/licença revisada e operação autorizada. Sem eles, usar documentação oficial, runner e revisão local, declarando limites. Não enviar código privado a serviço externo nem fornecer credenciais por iniciativa própria.

Serena pode complementar navegação por símbolos em bases grandes; sem MCP, continuar com busca local. Repomix pode preparar contexto para transferência, mas exige seleção de arquivos e revisão de segredos antes de compartilhar. Beads pode fornecer tarefas prontas e dependências se já adotado. Promptfoo pode executar avaliações de IA quando configurado; fixtures locais não comprovam qualidade de um modelo real. Nenhuma dessas ferramentas vem instalada pelo KW.

Fontes oficiais consultadas em 06/12/2026:
- https://developers.openai.com/codex/skills
- https://developers.openai.com/codex/cloud/environments

Esses endereços redirecionam atualmente para ChatGPT Learn. Suporte a plugin/CLI não demonstra paridade automática no Cloud.
