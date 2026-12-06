# Revisão e preparação de entrega

1. Fixar ponto de comparação correspondente ao pedido. Resolver referência, inspecionar commits, diff, arquivos novos e mudanças locais. Explicar baseline inferido; perguntar se a escolha alterar materialmente o escopo.
2. Identificar especificação e padrões do projeto. Sem especificação, usar pedido atual e contratos existentes, deixando a limitação explícita.
3. Fazer duas passagens: conformidade do comportamento com o pedido; correção e manutenção segundo padrões do projeto. Sequencialmente por padrão. Revisão por agente separado depende de autorização e ferramentas.
4. Priorizar defeitos com efeito concreto. Rastrear consumidores e caminhos de erro; carregar segurança, web e dados conforme impacto. Separar regressão, dívida anterior e preferência de estilo.
5. Registrar arquivo/linha, disparo, consequência, evidência, severidade pelo impacto e correção sugerida. Verificar falsos positivos lendo contexto e reproduzindo quando possível. Sem prova suficiente, apresentar hipótese.
6. Para pedido de revisão, entregar achados antes de alterar. Para implementação autorizada, corrigir defeitos introduzidos no escopo e revalidar.

## Fechar

Explicar problema e comportamento resultante, checks e lacunas. Não dizer revisão independente quando o mesmo agente fez ambas as passagens. PR solicitado descreve mudança final, evidência e riscos. Publicar PR, merge, release ou deploy somente dentro da autorização atual.

Preparação local não é lançamento em produção. Conferir backup, migração, rollback e monitoramento quando aplicáveis; não implantar por simples menção a entrega. Alteração posterior invalida a evidência afetada.

Duas perspectivas de revisão informadas por Matt Pocock; prova de conclusão, por Superpowers. Pacotes especializados adicionais são opcionais.
