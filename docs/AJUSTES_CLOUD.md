# KW 0.2.0 — execução adaptativa

Atualização de 06/12/2026 solicitada para considerar ambiente, contexto, tempo, uso do plano e ferramentas disponíveis no Codex Cloud.

## Estrutura e decisões

Manter uma entrada `kw`, coordenando seis áreas internas completas por procedimento: produto/arquitetura, design/experiência, implementação, qualidade/segurança, implantação/operação e coordenação. Carregar referências conforme a tarefa, sem instalar centenas de skills ou seis orquestradores concorrentes.

Acrescentar recursos/execução, design e implantação/operação, mantendo os procedimentos existentes de dados, segurança, testes e continuidade. Não afirmar que instruções equivalem a infraestrutura, ferramentas ou homologação.

## Comportamento esperado

| Condição | Ação KW | Limite |
| --- | --- | --- |
| Trabalho multietapas | Inventariar e selecionar capacidades necessárias; planejar fatias verificáveis | Inventário não comprova funcionamento de CLI/serviço |
| Cota, contexto ou tempo desconhecidos | Registrar desconhecido; evitar lote grande, preservar progresso | Não existe API de cotas embutida no KW |
| Falta de Docker/browser/rede | Continuar tarefas independentes e registrar execução pendente | Não trocar requisito real por inspeção estática silenciosamente |
| Contexto extenso | Ler trechos e referências sob demanda; manter estado compacto no projeto | Não há memória externa ou retomada agendada automática |
| Erro repetido sem evidência nova | Interromper repetição idêntica e diagnosticar | Sem loops ilimitados de instalação, teste ou deploy |
| Paralelismo | Usar apenas se autorizado e disponível, com contratos de integração | Sem concorrência obrigatória ou ganho de desempenho prometido |
| Preparar implantação | Produzir artefatos adequados e gates de validação no destino | Não equivale a publicar ou validar produção |

## Código acrescentado

`preflight.py` é um inventário somente de leitura. Usa biblioteca padrão, identifica executáveis no PATH e nomes de manifests no projeto. Não executa os binários encontrados, não abre conteúdos do projeto, não acessa rede e não coleta credenciais. Reporta daemons, sessões browser, serviços e cotas como não verificados/desconhecidos até evidência apropriada.

O instalador existente distribui o novo script e referências junto com a skill. Manifesto e validador foram atualizados para 0.2.0; atualização mantém recusa de sobrescrita e backup explícito.

## Fontes oficiais conferidas

- [Skills de repositório e carregamento](https://developers.openai.com/codex/skills)
- [Ambientes Cloud, setup e acesso à rede](https://developers.openai.com/codex/cloud/environments)
- [Docker Compose em produção](https://docs.docker.com/compose/how-tos/production/)
- [Nginx: configuração, proxy e reload](https://nginx.org/en/docs/beginners_guide.html)
- [Segurança de GitHub Actions](https://docs.github.com/en/actions/reference/security/secure-use)

Consultadas em 06/12/2026. Documentação de host pode redirecionar para ChatGPT Learn. Nenhuma quota numérica de hardware, contexto, tempo ou plano foi codificada: valores variam por ambiente e podem não estar expostos.

## Critério de conclusão

Validar integridade, links e scripts localmente; exercitar inventário em capacidades presentes/ausentes, recusa de projeto inexistente e ausência de execução externa/leitura de segredos. Conferir comportamento do protocolo com um cenário de recursos limitados. Ver resultados e limites em [VALIDACAO.md](VALIDACAO.md).

Descoberta nativa no Cloud, execução de container/browser, deploy real e restauração operacional continuam pendentes até ocorrerem nos respectivos ambientes. O KW oferece procedimentos para realizá-los, sem transformar ausência de acesso em aprovação.
