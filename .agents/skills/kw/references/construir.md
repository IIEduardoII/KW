# Implementação incremental

1. Confirmar baseline, arquivos alterados e convenções. Registrar referência inicial de revisão; não criar commits ou branches por cerimônia.
2. Selecionar tarefa com dependências satisfeitas. Ler consumidores, contratos e testes antes de editar.
3. Para comportamento ou bug, escolher interface que exponha o efeito real. Escrever teste pequeno com resultado esperado independente da implementação. Preferir runner e fixtures existentes.
4. Confirmar falha pela razão correta. Erro de instalação/import/fixture não demonstra o bug. Para código já corrigido, demonstrar sensibilidade por comparação segura ou registrar a falta de evidência anterior; não fabricar ciclo vermelho.
5. Implementar a menor fatia completa, verificar e repetir. Evitar testes especulativos em massa antes do feedback.
6. Refatorar no escopo, com comportamento protegido. Remover abstrações desnecessárias; não reescrever o projeto como efeito colateral.
7. Se descoberta invalidar a especificação, registrar e resolver a decisão necessária, sem substituir silenciosamente o pedido.
8. Carregar `verificar.md` e `revisar.md` antes da entrega. Atualizar documentação de contrato tornada incorreta.

## Exceções e integração

Texto, configuração declarativa e ajustes visuais pequenos podem ser melhor validados por parse, build, diff ou inspeção. Não criar teste que apenas repita o arquivo editado. Explicar a escolha; não declarar TDD se ele não ocorreu.

Preservar lockfile autoritativo; revisar nova dependência conforme `seguranca.md`. Sem serviço disponível, registrar bloqueio e continuar partes independentes. Mock não comprova integração real.

Com paralelismo autorizado, definir área de escrita, contrato e dependências de cada tarefa. Integrar antes dos checks finais; coordenar arquivos compartilhados. Fazer commits claros quando fizer parte do fluxo autorizado, sem publicar segredos.

Práticas selecionadas de Matt Pocock e Superpowers. KW não exige subagentes nem aprovação repetida entre tarefas autorizadas.
