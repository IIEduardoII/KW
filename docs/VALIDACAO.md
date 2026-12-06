# Validação KW 0.1.0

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
