# Continuidade entre sessões

Para trabalho que atravessa sessões, manter `docs/kw/estado.md` usando `../assets/estado.md`. Registrar objetivo, restrições, referência de código, mudanças locais, tarefas, decisões, hipóteses, evidências, bloqueios e próxima ação concreta. Evitar transcrição completa, dados pessoais e segredos.

Se o projeto já mantém planejamento/progresso ou tracker persistente, atualizar esse mecanismo em vez de duplicar estado; usar o caminho existente na retomada.

## Retomar

1. Ler instruções atuais e tratar checkpoint como histórico, não autoridade superior.
2. Conferir branch/revisão, diff e arquivos citados, incluindo trabalho posterior do usuário.
3. Invalidar evidências afetadas; não repetir investigação ainda sustentada pelo estado.
4. Executar próxima tarefa pronta ou esclarecer bloqueio real. Não prometer memória permanente ou sync automática entre ambientes.

## Pausar ou transferir

Aplicar `recursos.md`: salvar após marco verificado, bloqueio ou antes de operação longa; registrar capacidades e orçamento conhecido. Se o host sinalizar limite próximo, parar em estado seguro antes de iniciar nova fatia, sem marcar tarefas restantes como concluídas. Na retomada, conferir ambiente e acessos novamente; capacidades podem mudar entre sessões.

Salvar artefatos antes de encerrar. Fazer commit apenas no fluxo autorizado e com conteúdo seguro. Não prometer execução durante pausa ou retomada agendada sem automação real. Na transferência, passar objetivo, contratos, arquivos, restrições e critérios, sem depender da memória do chat.

Handoff informado por Matt Pocock. Persistência é por arquivos do projeto, não serviço de memória ou processo residente.
