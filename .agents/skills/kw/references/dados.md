# Dados, APIs e migrações

Procedimento próprio KW, guiado pelos riscos dos projetos do usuário. Não pressupor banco ou provedor.

1. Inspecionar esquema, constraints, índices, queries, autorização e mecanismo de migração. Confirmar banco, versão e ambiente antes de gerar sintaxe.
2. Definir invariantes: unicidade, relacionamentos, saldo/contagem, posse e estados permitidos. Identificar transações e efeitos que podem se repetir.
3. Especificar entrada/saída de API, erros, paginação, repetição e compatibilidade. Validar no servidor e testar negações relevantes.
4. Identificar leitores/escritores antigos e novos. Preferir sequência compatível: adicionar estrutura → permitir convivência → migrar em lotes verificáveis → mudar consumidores → remover legado quando autorizado e seguro.
5. Separar reversibilidade de rollback com perda de dados. Documentar recuperação, backup e teste de restauração antes de mudança destrutiva. Backup existente não prova restauração.
6. Testar versão anterior com dados sanitizados, estado vazio, volume relevante e falha parcial. Conferir constraints e invariantes, não só criação do zero.
7. Medir locks, backfill e queries no ambiente autorizado. Não afirmar ausência de downtime sem evidência.

## Filas e offline

Usar ids estáveis, retries como parte do contrato, limites/backoff e observabilidade de falhas. Distinguir requisição falha de operação efetivada cuja resposta se perdeu. Testar duplicidade e ordenação.

Para sync, registrar pendente/sincronizado/conflitante, regra de resolução e exclusão. Testar edição em duas origens, reconexão, logout e atualização. Não presumir que last-write-wins atende ao produto.

Construir e testar scripts de desenvolvimento no escopo autorizado. Não aplicar em produção ou apagar dados sem autorização pertinente. Banco indisponível implica execução pendente, não validação simulada.
