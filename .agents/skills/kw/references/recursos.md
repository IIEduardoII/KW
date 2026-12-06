# Recursos, contexto e execução adaptativa

Este módulo governa as seis áreas KW. Não é um controlador de cotas nem amplia limites do host.

## Inventário antes de planejar trabalho extenso

1. Confirmar projeto, diretório, instruções e alterações existentes. Não usar recursos de outro projeto por inferência.
2. Distinguir `DETECTADO` (executável/arquivo existe), `VERIFICADO` (operação necessária foi executada com evidência), `INDISPONÍVEL` (falha observada), `NÃO VERIFICADO` e `NÃO APLICÁVEL`. Presença de CLI não comprova serviço, permissão ou compatibilidade.
3. Executar `../scripts/preflight.py` relativo à skill, com `--project` apontando ao projeto, ou fazer inventário manual equivalente. O script não testa rede, daemon, contas ou consumo; não ler segredos para preencher lacunas.
4. Verificar somente capacidades exigidas pela tarefa, usando ferramenta própria do host quando houver. Comandos devem ter timeout apropriado, escopo local e saída delimitada. Não instalar runtimes, browsers ou iniciar serviços só para completar inventário.
5. Tratar limites de plano, contexto, execução, CPU/RAM/disco e simultaneidade como desconhecidos quando o host não os expuser. Registrar limites fornecidos pelo usuário/host; não inventar cota restante ou prometer dias de execução contínua.

## Planejar sem desperdiçar contexto ou uso

- Escolher uma fatia completa de comportamento por vez. Manter fila de dependências e critérios para todas as entregas restantes, sem prometer concluí-las numa única sessão.
- Carregar apenas módulos e trechos de código necessários. Usar buscas por símbolo/erro e leitura localizada. Não concatenar repositório inteiro, logs completos ou toda a pesquisa em cada retomada.
- Reutilizar evidências do mesmo estado do código; invalidar o que mudou. Resumir resultado e apontar artefato, evitando repetir saídas extensas.
- Começar com checks focados e ampliar conforme risco. Não pular integração, segurança ou contrato exigido para economizar uso; particionar o trabalho e registrar a pendência.
- Se houver orçamento de tempo explícito, reservar parte para validação e checkpoint. O orçamento orienta o lote; não é promessa de prazo nem permissão para trabalho após o turno.
- Executar sequencialmente por padrão. Só paralelizar tarefas independentes se autorizado e se houver capacidade real. Definir arquivos e critérios de integração; manter concorrência limitada ao necessário. Mais agentes não são garantia de rapidez ou qualidade.

## Contornar limitações com transparência

| Limitação observada | Trabalho que pode continuar | Evidência que permanece pendente |
| --- | --- | --- |
| Docker ausente ou daemon sem acesso | Editar e revisar Dockerfile/Compose; testes nativos se equivalentes | Build de imagem, runtime, rede/volumes e saúde do container |
| Browser indisponível | Código, build, testes de componentes já disponíveis e inspeção estática | Jornada interativa, instalação PWA, inspeção visual e auditoria manual |
| Rede restrita | Usar código, caches e documentação disponível; preparar artefatos offline | Downloads, integração externa, atualidade documental não confirmada |
| Serviço ou credencial indisponível | Contratos com fixtures sanitizadas e validação local | Autenticação e comportamento ponta a ponta do serviço real |
| Tempo, cota ou contexto insuficientes | Fechar a fatia segura e salvar checkpoint | Entregas restantes e checks não executados |

Essas alternativas só substituem o requisito quando o usuário/contrato aceitar a equivalência. Não trocar banco, provedor ou arquitetura para contornar limitação do ambiente temporário sem avaliar o projeto de destino.

## Interrupção, repetição e recuperação

Salvar checkpoint após marco verificado, bloqueio ou antes de operação longa/arriscada. Incluir comandos de retomada e validações pendentes. Se o mesmo erro se repetir sem nova evidência, parar a repetição idêntica: diagnosticar, trocar abordagem de forma justificada ou informar o bloqueio. Retry automático só para falha transitória, com limite/backoff adequado e operação idempotente.

Antes de encerrar, listar o que foi implementado, executado, apenas inspecionado e bloqueado. Não encerrar servidor/daemon do usuário; limpar somente processos temporários que esta tarefa criou e cuja identidade foi verificada. Não deixar watchers ou jobs remotos para simular execução após o turno.
