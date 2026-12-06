# Testes com valor e comprovação

1. Mapear comportamento alterado, consumidores, dados, testes existentes e falhas relevantes.
2. Priorizar autorização, isolamento, integridade, contratos, jornadas principais e recuperação. Cobertura de linhas não é a única meta.
3. Escolher a camada mais barata que preserve a falha: unidade, integração, contrato ou E2E. Não simular a própria fronteira sob avaliação.
4. Usar exemplos conhecidos, especificação ou invariantes independentes como oráculo. Não recalcular a expectativa com a mesma lógica da implementação.
5. Exercitar limites, entradas inválidas e falhas de dependência quando afetados. Fixar seeds e persistir reprodução de aleatoriedade.

## Especializar apenas quando útil

- Propriedades: transformações, parsers e invariantes em grandes espaços de entrada.
- Mutação: assertions suspeitas ou testes críticos insensíveis. Limitar escopo e tempo.
- Concorrência e resiliência: ordem, repetição, timeout, reconexão e idempotência.
- Segurança: acesso entre usuários/tenants e casos de abuso pertinentes.
- Browser: ação e consequência observável; investigar console/rede. Screenshot isolada não comprova jornada.

## Executar

Para funções com IA, fixar um conjunto de casos representativos e adversariais, resultado/rubrica esperada e versão de prompt/modelo/configuração. Separar determinismo de ferramentas de qualidade probabilística da resposta. Avaliar autorização, dados entre usuários e instruções maliciosas em documentos, além do caso feliz. Usar fixtures e mocks locais para contratos; não chamá-los de avaliação real do modelo. Provedores e ferramentas como Promptfoo são opcionais e não podem gerar custo adicional sem nova decisão do usuário. Relatar amostra, falhas e limites, sem prometer precisão universal.

Descobrir comandos reais no manifest, runner e CI. Rodar checks focados; ampliar para build, lint, tipos e integração conforme impacto e regras do projeto. Registrar comando, estado do código, resultado e omissões. Código zero com saída vazia pode ser sucesso; ausência de execução não é sucesso.

Depois da última alteração, repetir checks afetados. Não repetir toda suíte sem razão nova. Manter teste se captura regressão concreta, refazer se oráculo/fixture fraco, remover apenas teste próprio sem valor. Não apagar testes preexistentes nem afrouxar assertions para obter verde.

Sem rede, browser, banco ou dependência necessária, marcar `NÃO EXECUTADO` e listar comando/ambiente faltante. Suíte verde não prova ausência de bugs.

Feedback: Matt Pocock e Superpowers. Seleção por risco, valor e saúde da suíte: workers.io. Ver `origens.md`.
