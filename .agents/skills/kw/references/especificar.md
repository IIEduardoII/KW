# Especificação e arquitetura

Antes de ampliar o produto, identificar problema, usuários, resultado esperado e como seu sucesso será observado. Priorizar entregas por valor, risco e dependência; manter roadmap curto quando houver múltiplas etapas. Não inventar demanda, entrevistas ou métricas observadas. Separar hipótese de produto de requisito confirmado e validação técnica de aceitação pelo usuário.

1. Ler comportamento atual, contratos públicos e decisões existentes. Separar pedido confirmado, hipótese reversível e pendência bloqueadora.
2. Descrever resultado do usuário, fora de escopo e restrições de custo, dados, ambiente e compatibilidade. Para correção pequena, registrar brevemente; não exigir PRD completo.
3. Para trabalho extenso, criar `docs/kw/especificacao.md` com requisitos numerados e critérios de aceite. Incluir entrada, condição, ação, resultado, falhas e permissões relevantes. Não transformar sugestões em requisitos.
4. Modelar termos ambíguos num glossário, preferindo o existente. Não renomear conceitos estabelecidos sem necessidade.
5. Mapear interfaces e dependências afetadas. Esconder complexidade atrás de contratos pequenos e testáveis. Identificar onde testes exercem comportamento real, sem impor arquitetura por camadas ou microserviços.
6. Para decisões difíceis de reverter, comparar alternativas e registrar motivo, consequência e critério de reconsideração em ADR. Usar stack existente quando suficiente; não presumir React, Supabase ou MySQL.
7. Dividir entrega em fatias verticais: comportamento utilizável, arquivos prováveis, dependências, critério de aceite, comando de verificação e riscos. Evitar construir camadas isoladas para só integrar no final.
8. Ordenar por dependências. Registrar tarefas como `PENDENTE`, `EM ANDAMENTO`, `BLOQUEADO` ou `CONCLUÍDO`, exigindo evidência de conclusão. Manter `docs/kw/tarefas.md` se atravessar sessões.

Perguntar quando faltar decisão material de produto, autorização ou contrato irreversível. Não impor entrevistas, contagens de linhas ou percentuais de confiança arbitrários. Se houver OpenSpec, Spec Kit, Beads ou planejamento em arquivos, usar seus artefatos como fonte da verdade; não criar tracker/especificação concorrente nem instalar frameworks automaticamente. Continuar à implementação quando já solicitada; pedido apenas de plano termina aqui.

Alinhamento, domínio e fatias verticais são informados por Matt Pocock; ciclo de desenvolvimento, por Addy Osmani. Ver `origens.md`.
