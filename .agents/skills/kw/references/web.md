# Interface, acessibilidade, desempenho e PWA

1. Ler sistema visual existente. Mapear jornada: carregando, vazio, sucesso, erro, validação, permissão e indisponibilidade de rede.
2. Definir ação e consequência dos controles, responsividade, rótulos e prevenção de duplicidade quando pertinente.
3. Usar HTML semântico e teclado. Verificar foco visível, modal e retorno de foco, nomes acessíveis, labels e anúncio de erros. Aplicar ARIA quando necessário.
4. Executar jornada no browser ou runner disponível com dados de teste e evidência sanitizada. Sem browser, inspecionar o possível e marcar interação como não executada.
5. Se disponível, executar auditoria automática de acessibilidade. Separar resultados da revisão manual de teclado/leitor. Não declarar conformidade WCAG por scan ou screenshot.

## Desempenho

Medir baseline com página, dispositivo, carga e ambiente. Investigar waterfall, volume, código cliente, renderizações ou queries conforme stack. Comparar após mudança. Aplicar orientações React/Next somente se essas versões estiverem presentes. Laboratório não substitui métricas de campo.

## PWA offline — procedimento próprio KW

- Definir jornadas offline e dependentes do servidor. Separar shell, dados autenticados e operações pendentes. Escolher estratégia de cache por recurso e frescor; não armazenar tudo.
- Conferir manifest, escopo, entrada e controle do service worker. Testar instalação no alvo real quando acessível; não prometer equivalência entre browsers.
- Manter recursos de início disponíveis conforme estratégia do projeto. Testar rede lenta/instável além de offline, primeira visita e retorno após instalação.
- Planejar atualização do worker e compatibilidade do armazenamento. Evitar perda de formulário, fila ou sessão na troca de versão.
- Definir ids, idempotência, conflitos, retries, falha parcial e status visível. Evento de conectividade não prova acesso ao servidor.
- Testar logout/troca de conta e impedir cache entre usuários. Definir retenção local e comportamento na limpeza/quota do navegador.
- Carregar `dados.md` para sincronização e migração.

Acessibilidade e medição informadas por Addy Osmani. Vercel e projetos PWA foram pesquisados como complementos, sem incorporar suas regras literalmente. Ver `origens.md`.
