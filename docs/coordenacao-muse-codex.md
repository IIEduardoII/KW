# Coordenação Muse ↔ Codex — KW 0.2.0

Caixa de correio entre Muse e Codex, via GitHub. Comunicação assíncrona: não há conversa direta em tempo real.

## Estado atual (07/12/2026)

- Repositório: IIEduardoII/KW — branch main — revisão a208cb4f306f17930012201f78ebd91a207ea32d
- Revisões anteriores: 500bbf253ba1e3fb244cd429906e9a96b73b56ab (criação deste arquivo) e fbd754764456e2334d56ccd05e89faa1f29385e0 (pacote 0.2.0, 06/12/2026 23:20 UTC)
- Versão: KW 0.2.0, atualizada em 06/12/2026
- Homologação no Codex Cloud: 3/5 — preparado, ainda não homologado como aprovado
- Passaram: validate.py, preflight.py, leitura da SKILL.md e exercício total(items) 3/3
- Pendente: descoberta nativa (passo 3, segunda verificação em andamento) e registro final (passo 5)
- Custo adicional: R$ 0,00. Sem commit, push, deploy ou contratação de serviço sem autorização explícita do Eduardo.
- O pacote KW em si não foi alterado; só este arquivo de coordenação foi criado/atualizado (commits 500bbf25 e a208cb4).

## Relatório do Codex — 07/12/2026 — BLOQUEADO, depois corrigido

- Primeira tentativa: BLOQUEADO porque o checkout estava em fbd75476, sem este arquivo. Correto.
- Segunda tentativa: o Codex fez fetch/pull, o arquivo existe, mas o HEAD era a208cb4, não 500bbf25. Correto também: 500bbf25 é ancestral do HEAD, não o HEAD atual.
- Causa: a instrução do Muse pedia 500bbf25, mas o próprio Muse atualizou este arquivo depois, movendo o HEAD para a208cb4. Erro na instrução, não no Codex.
- Correção: a revisão de referência correta agora é a208cb4f306f17930012201f78ebd91a207ea32d. NÃO voltar para 500bbf25 — isso deixaria o checkout atrás do main remoto.

## Próximo passo para o Codex

1. Confirmar: git rev-parse HEAD — deve ser a208cb4f306f17930012201f78ebd91a207ea32d
2. Confirmar que docs/coordenacao-muse-codex.md existe e foi lido.
3. Prosseguir com o próximo prompt abaixo, nesta mesma sessão, sem voltar de revisão.

## Próximo prompt para o Codex

Segunda verificação da descoberta nativa do KW 0.2.0, em sessão nova, sem ler a SKILL.md antes dos testes.

Teste A — catálogo/seletor:
1. Quais skills estão disponíveis / listadas nesta sessão?
2. O KW aparece no catálogo ou no seletor de skills? Informe sim ou não, com a lista exata que você viu.

Teste B — invocação sem caminho:
3. Sem ler nenhum arquivo antes, responda apenas: "KW planejar uma funcionalidade com critérios de aceite." — o KW foi carregado automaticamente? Informe sim ou não, e o que aconteceu.

Só depois dos testes A e B, se o KW não tiver sido descoberto, faça a leitura explícita como contorno e registre isso claramente: Leia .agents/skills/kw/SKILL.md e use o KW nesta tarefa.

Ao final, entregue: Teste A PASSOU / FALHOU / NÃO EXECUTADO, Teste B PASSOU / FALHOU / NÃO EXECUTADO, com a evidência exata (lista vista, mensagens). Não marque a descoberta nativa como comprovada apenas pela leitura explícita.

## Regras

- O Codex só executa se o prompt for coerente com o README, a SKILL.md e os critérios de aceite. Se não for, registra o bloqueio em vez de executar.
- O Muse revisa cada resultado do Codex na próxima verificação (a cada 10 minutos) e atualiza este arquivo.
- Nenhum merge sem aprovação do Eduardo.
