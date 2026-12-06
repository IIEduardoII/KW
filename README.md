# KW

**Desenvolvimento com evidências para Codex Cloud.** Edição 0.2.0, atualizada em 06/12/2026.

KW é uma curadoria adaptada de práticas selecionadas da coleção atual de Matt Pocock, complementadas por Addy Osmani, Superpowers e workers.io. O nome da distribuição passa a ser KW; os autores e créditos continuam preservados. Não é um fork integral nem contém todas as skills dessas coleções.

Uma entrada `kw` coordena seis áreas e carrega seus procedimentos conforme a tarefa. São áreas internas, não seis skills independentes instaladas no seletor. O pacote mantém uma única entrada e evita orquestradores concorrentes.

| Área | Procedimentos |
| --- | --- |
| Produto e arquitetura | Problema, prioridades, requisitos, contratos, decisões e tarefas |
| Design e experiência | Direção visual, tokens, componentes, jornadas e acessibilidade |
| Implementação | Fatias verticais, frontend/backend, integrações e dados |
| Qualidade e segurança | Diagnóstico, testes por risco, revisão, desempenho e proteção |
| Implantação e operação | CI/CD, Docker/Nginx quando adequados, deploy autorizado, saúde, backup e recuperação |
| Coordenação KW | Recursos disponíveis, contexto, lotes, evidências, bloqueios e retomada |

O fluxo é entender → projetar → implementar → verificar → implantar → acompanhar. Só entram as etapas pertinentes e autorizadas. Os procedimentos de design e operação não instalam ferramentas nem comprovam deploy ou testes com usuários por si mesmos.

## Adaptação ao ambiente

Antes de trabalho extenso, o KW confere capacidades e organiza lotes verificáveis. Não presume recursos ilimitados, cota restante, Docker daemon, browser, MCP ou acesso externo. Salva checkpoints em marcos e bloqueios, carrega instruções sob demanda e evita repetir leituras/checks ainda válidos.

```bash
python3 .agents/skills/kw/scripts/preflight.py --project .
```

O inventário apenas identifica executáveis e nomes de manifests locais. Não executa as ferramentas, não lê arquivos de segredos, não faz rede e não mede cota do plano. A disponibilidade real das operações necessárias deve ser verificada separadamente. Se faltar capacidade, o trabalho independente continua e os testes dependentes ficam explicitamente pendentes, sem reduzir o pedido silenciosamente.

## Usar neste repositório

Selecionar `IIEduardoII/KW` e a branch com estes arquivos no ambiente Codex Cloud. Pedir:

```text
Leia .agents/skills/kw/SKILL.md e use o KW para analisar este projeto.
Confira o ambiente e informe o que consegue verificar antes de implementar.
```

Se KW estiver disponível no seletor de skills, também pode ser invocado diretamente. O formato e a leitura explícita estão preparados; a descoberta automática na sessão Cloud do usuário precisa ser conferida no próprio host.

Exemplos de pedidos:

- `KW planejar uma funcionalidade com critérios de aceite.`
- `KW implementar a próxima tarefa e verificar o comportamento.`
- `KW depurar esta falha e comprovar a correção.`
- `KW revisar as mudanças desde a referência indicada.`
- `KW design: defina e implemente uma interface coerente com o projeto.`
- `KW implantar: prepare a entrega para meu servidor Docker/Nginx e indique o que precisa ser validado no destino.`
- `KW retomar a partir de docs/kw/estado.md, conferindo o código atual.`

São argumentos em linguagem natural, não comandos de terminal ou slash commands registrados.

## Instalar em outro projeto

Com um checkout local deste repositório e Python 3.10+:

```bash
python3 scripts/validate.py
python3 scripts/install.py /caminho/do/projeto --dry-run
python3 scripts/install.py /caminho/do/projeto
```

O destino é `.agents/skills/kw`. O instalador não altera `AGENTS.md`, não usa rede e recusa sobrescrita diferente. Conferir e versionar os arquivos no projeto de destino. Se necessário, acrescentar manualmente ao `AGENTS.md` existente uma referência à entrada KW, preservando suas regras.

Para atualização deliberada após comparar a instalação existente:

```bash
python3 scripts/install.py /caminho/do/projeto --replace-with-backup
```

A cópia anterior fica em `.agents/kw-backups/`, fora da descoberta de skills. Para desfazer, comparar as pastas, preservar eventuais mudanças posteriores e restaurar a cópia anterior deliberadamente; o instalador não executa rollback destrutivo automático. Ele recupera a instalação anterior se a renomeação final de uma atualização falhar.

## Verificação e limites

```bash
python3 scripts/validate.py
python3 scripts/test_install.py
python3 scripts/test_preflight.py
```

Os checks verificam integridade e comportamento do instalador. Não comprovam que um aplicativo funciona ou que o Cloud descobriu a skill. Não há daemon, chamadas pagas, MCP ou navegador embutido. KW não remove cotas de uso do Codex. Context7, Playwright e scanners são opções, sem instalação automática.

- [Pesquisa e decisões](docs/PESQUISA_GITHUB.md)
- [Ajustes de recursos, design e operação](docs/AJUSTES_CLOUD.md)
- [Fontes fixadas e arquivos inspecionados](docs/fontes.lock.json)
- [Validação e pendências](docs/VALIDACAO.md)
- [Entrada da skill](.agents/skills/kw/SKILL.md)
- [Créditos](.agents/skills/kw/references/origens.md)

Baseado em pesquisa de fontes públicas, sem promessa de varredura de todo o GitHub ou ganho de produtividade medido. Custo adicional previsto pelo pacote: R$ 0,00, utilizando ferramentas existentes; serviços externos têm condições próprias e permanecem opcionais.
