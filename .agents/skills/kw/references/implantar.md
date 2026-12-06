# Implantação e operação

## Definir o destino real

1. Identificar aplicação, stack, artefato/revisão, ambiente atual, destino e autorização. Diferenciar preparar arquivos, homologar e publicar em produção.
2. Usar infraestrutura existente. Considerar Docker + Nginx quando adequado ao destino, sem presumir daemon no Cloud nem impor containers a hospedagem que não os usa.
3. Mapear runtime, build, porta, armazenamento, banco, rede, segredos, domínio/TLS e dependências. Não provisionar recursos, comprar domínio ou ativar plano pago. Se custo zero não puder ser confirmado para o destino, preparar artefatos e registrar o bloqueio.
4. Consultar documentação oficial e versão aplicável antes de comandos específicos de provedor. Não copiar receita universal de deploy. Sem rede, rotular instrução de versão não confirmada e não executá-la como se estivesse validada.

## Preparar artefatos reproduzíveis

- Definir build determinístico conforme lockfile, configuração de execução e secrets por mecanismo apropriado do destino. Manter exemplos sem valores reais.
- Para Docker quando adotado: revisar imagem base, contexto, `.dockerignore`, usuário, dependências de runtime, portas, healthcheck e política de reinício. Validar sintaxe/build/runtime separadamente quando houver ferramentas. CLI presente não prova daemon.
- Para Compose quando adotado: conferir volumes persistentes, redes, dependências saudáveis, portas e conflitos; não publicar banco por padrão. Não usar volume como substituto de backup.
- Para Nginx quando adotado: conferir proxy, cabeçalhos, limites, timeouts, WebSocket quando necessário, cache e HTTPS conforme aplicação. Executar validação de configuração antes de reload autorizado; não desligar serviço existente para liberar porta.
- Para CI/CD solicitado: montar pipeline com checks do projeto, artefatos identificáveis e gates por ambiente. Restringir permissões, tratar contribuições não confiáveis e evitar segredos em logs. Conferir políticas e cotas do runner; não prometer minutos gratuitos ilimitados.
- Para banco: seguir `dados.md`, considerando restauração e compatibilidade de versões antes de cutover.

## Executar quando autorizado e possível

1. Definir evidência de sucesso e condição de rollback antes de mudar o destino. Confirmar que backup/recuperação requeridos foram testados no ambiente apropriado.
2. Validar em homologação quando disponível. Se não houver acesso, entregar arquivos e comandos revisados com execução pendente; não declarar deploy feito.
3. Aplicar somente alterações autorizadas e registrar revisão/artefato implantado. Não repetir publicação às cegas após timeout: conferir estado/recibo antes de tentar de novo.
4. Verificar saúde real, rota principal, autenticação/negação, banco, persistência e dependências afetadas. Separar processo iniciado de serviço utilizável.
5. Se o critério falhar, conter impacto e executar recuperação apenas no escopo autorizado. Não reverter migração com perda de dados por automatismo.

## Acompanhar e recuperar

Definir logs estruturados sem segredos, sinais de saúde, métricas ligadas à jornada e alertas úteis com ferramentas existentes. Não contratar observabilidade externa por iniciativa própria. Documentar como reconhecer, investigar, conter e recuperar falhas.

Para backup, definir escopo, retenção, acesso e objetivos de recuperação acordados; demonstrar restauração num destino seguro antes de afirmar recuperação validada. Registrar retenção também de dados pessoais e caches pertinentes.

Para incidente, priorizar impacto e preservação de evidência sanitizada, identificar mudanças recentes e reduzir risco antes de otimizar. Atualizar procedimento operacional com causa, ação, validação e prevenção, sem atribuir certeza a hipóteses.

## Evidência mínima de entrega

Registrar ambiente, revisão, artefato, comandos/checks realizados, saúde observada, migração, referência do backup, limites de rollback e pendências. Testes locais de arquivos de deploy não comprovam TLS, DNS, runtime ou disponibilidade do servidor real.
