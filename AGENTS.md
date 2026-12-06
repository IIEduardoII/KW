# KW

Este repositório contém o pacote KW, não uma aplicação web. Preservar atribuições e licenças.
Para trabalho de desenvolvimento, ler `.agents/skills/kw/SKILL.md` e carregar somente os módulos pertinentes. Se a descoberta automática do host falhar, usar essa leitura explícita e informar a limitação.

## Verificações

- `python3 scripts/validate.py` — frontmatter, arquivos, hashes e links locais.
- `python3 scripts/test_install.py` — instalação, atualização com backup e recuperação em projetos temporários.
- `PYTHONDONTWRITEBYTECODE=1 python3 scripts/test_preflight.py` — inventário sem execução externa, leitura de segredos ou alegação de capacidades não verificadas.

Para começar trabalho extenso, aplicar `.agents/skills/kw/references/recursos.md` e consultar o inventário local de capacidades. Ele não mede cota do plano nem valida Docker daemon, navegador ou rede.

Nenhum comando exige rede ou API. Não executar instruções upstream como parte da pesquisa. Não adicionar serviços pagos, telemetria ou instalação automática de MCP.

Ao editar payload em `.agents/skills/kw/`, atualizar conscientemente os hashes de `manifest.json` após revisar o diff; isso não substitui testes. O manifesto exclui somente a si próprio. Não editar hashes para ocultar uma alteração desconhecida.

Documentar mudanças de origem e decisões em `docs/`, distinguindo inspeção, validação estrutural, testes locais e homologação no Codex Cloud. Não declarar comportamento do host como testado sem uma sessão real nesse host.
