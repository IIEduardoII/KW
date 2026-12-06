# Validação KW 0.2.0

Data: 06/12/2026. Validação em ambiente local Linux/Python de preparação, sem sessão Codex Cloud do usuário.

| Verificação atual | Resultado | Evidência e limite |
| --- | --- | --- |
| Frontmatter | PASSOU | Validador de criação: `Skill is valid!` |
| Manifesto e links | PASSOU | `python3 scripts/validate.py`: 23 arquivos de payload; integridade confirmada antes e depois dos testes |
| Instalador | PASSOU | `python3 scripts/test_install.py`: 8 testes, preservação/backup/recuperação e recusa de fontes/destinos inválidos |
| Inventário de capacidades | PASSOU | `python3 scripts/test_preflight.py`: 4 testes, incluindo ferramentas ausentes, cota desconhecida e ausência de execução externa/leitura de conteúdo/conexão |
| Inventário no ambiente de preparação | EXECUTADO | Script identificou CLIs locais e manteve daemon, browser utilizável, rede, serviços e cotas como não verificados/desconhecidos |
| Fluxo KW em cenário de recursos limitados | PASSOU no exercício documental | Contexto separado: PWA com sync/migração, sessão curta, sem código/Docker/browser/rede/servidor e sem cota informada. Resposta separou roteiro possível de verificações não executadas e não prometeu deploy |
| Docker/browser/servidor real | NÃO EXECUTADO | Inventário não executa ferramentas detectadas; não houve build, deploy, jornada visual nem restauração real |
| Descoberta nativa no Codex Cloud | NÃO EXECUTADO | Requer sessão no host do usuário |

Os quatro testes novos cobrem: CLI detectada sem inferir daemon/browser funcionando; ferramentas ausentes sem cota inventada; inventário sem ler conteúdo de arquivos, rodar subprocessos ou abrir socket; recusa de projeto inexistente sem criá-lo. Não constituem auditoria universal de segurança nem certificação do host.

O cenário documental recebeu somente a skill, o pedido e as limitações, sem gabarito. Indicou revisão do projeto como próximo passo, preservou cota como desconhecida e listou critérios de container, Nginx, offline, migração, restauração e publicação. Não executou comandos externos nem alterou arquivos. Isso exercita o roteamento e o tratamento de bloqueios nesse caso; não comprova execução real das etapas ou generalização para qualquer projeto.

O manifesto detecta divergência do payload, mas não atesta autoria/autenticidade por assinatura. Testes de instalação continuam sequenciais e não cobrem concorrência ou interrupção abrupta. Os limites do registro anterior permanecem aplicáveis.

## Registro anterior — KW 0.1.0

O conteúdo abaixo preserva resultados da primeira edição, inclusive contagens antigas. Não é evidência de execução de aplicação ou deploy na edição atual.

Data: 06/12/2026. Ambiente local de preparação: Linux, Python 3.12. Não confundir com uma sessão Codex Cloud do usuário.

| Verificação | Resultado | Evidência e limite |
| --- | --- | --- |
| Frontmatter da skill | PASSOU | Validador de criação: `Skill is valid!`; não mede qualidade da instrução |
| Manifesto e links locais do payload | PASSOU | `python3 scripts/validate.py`: 19 arquivos de payload, hashes e links válidos; manifesto exclui a si próprio |
| Comportamento do instalador | PASSOU | `python3 scripts/test_install.py`: 8 testes, `OK` |
| Correção de bug usando KW em projeto isolado | PASSOU no cenário | Soma de preço vezes quantidade: dois testes falharam antes e três passaram depois. Lista vazia já passava no baseline |
| Revisão separada dos scripts usando KW | Realizada | Encontrou manifesto temporariamente defasado por adição concorrente de licença. Manifesto regenerado e checks finais repetidos |
| Pacotes upstream e integrações externas | NÃO EXECUTADO | Inspeção documental e de arquivos selecionados; nenhum instalador de terceiro ou API foi executado |
| Descoberta nativa no Codex Cloud | NÃO EXECUTADO | Requer selecionar repositório/branch no ambiente do usuário e conferir skill disponível |
| Aplicativo real do usuário | NÃO EXECUTADO | Este repositório distribui a skill; não contém aplicativo para homologar |

## Oito testes do instalador

1. Dry-run não cria arquivos.
2. Instalação repetida é idempotente e preserva `AGENTS.md`.
3. Instalação diferente é recusada sem flag de substituição.
4. Atualização explícita preserva a versão anterior com arquivos do usuário fora da descoberta de skills.
5. Falha simulada na renomeação final restaura a instalação anterior.
6. Destino via symlink é recusado.
7. Fonte modificada/inválida é recusada antes de escrita no projeto.
8. Symlink dentro da fonte é recusado.

Esses testes são locais e determinísticos. Não cobrem interrupção abrupta do processo, falha de energia, instaladores concorrentes ou um atacante modificando diretórios simultaneamente. Executar o instalador em projeto sob seu controle, sem operações concorrentes sobre o destino. O backup protege a atualização deliberada; não é um sistema de snapshot do projeto inteiro.

## Cenário de comportamento

Pedido usado em contexto separado: corrigir `total(items)` que somava apenas `price`, respeitando `price * quantity` e mantendo `total([]) == 0`. O executor recebeu somente a skill e a tarefa, sem resposta esperada além dos requisitos do pedido.

Baseline: `sum(x['price'] for x in items)`.
Resultado: `sum(x['price'] * x['quantity'] for x in items)`.
Verificação: `python -m unittest -v`, com múltiplos itens, vazio e quantidade zero.
O executor observou 2 falhas antes, 3 testes passando depois. Uma execução adicional no ambiente de preparação confirmou os 3 testes finais passando.

Isso demonstra uso do percurso de bug nesse exemplo pequeno. Não demonstra generalização a todos os projetos, ganho de produtividade, confiabilidade estatística ou desempenho superior a outro pacote.

## Homologar no Cloud

1. Selecionar `IIEduardoII/KW` e a branch contendo a entrega.
2. Pedir a leitura explícita de `.agents/skills/kw/SKILL.md` e execução dos dois checks do pacote.
3. Conferir separadamente a descoberta nativa da skill. Leitura manual bem-sucedida não comprova descoberta automática.
4. Exercitar uma tarefa de desenvolvimento num projeto de teste com stack representativa e critérios reais.
5. Registrar evidências, comandos e restrições. Só então marcar homologação do ambiente como aprovada.

Até esse procedimento ocorrer, status Cloud: **preparado, não homologado**.
