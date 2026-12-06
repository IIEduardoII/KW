# Design e experiência

## Descobrir e direcionar

1. Ler requisitos, público, jornada, conteúdo real e identidade existente. Separar informação fornecida de hipótese; não inventar pesquisa com usuários.
2. Para interface existente, preservar convenções úteis. Para direção nova, definir hierarquia visual, densidade, tom e referências pertinentes. Comparar alternativas apenas quando houver decisão relevante, sem produzir variações por obrigação.
3. Mapear arquitetura de informação, navegação e fluxos principais: entrada, ação, resposta, erro e recuperação. Incluir papéis/permissões, estados vazios, loading, offline e dispositivos-alvo.
4. Definir tokens coerentes: cores por função, tipografia, espaçamento, tamanhos, bordas, elevação e movimento. Preferir fontes/ativos existentes ou com licença confirmada e uso sem custo adicional. Não depender de fonte remota para funcionamento offline sem estratégia apropriada.

## Especificar componentes e construir

Criar inventário dos componentes reutilizáveis necessários e seus estados. Relacionar controles a ações reais; evitar botões decorativos, estatísticas inventadas ou telas sem comportamento. Priorizar clareza de conteúdo e hierarquia antes do acabamento.

Quando uma decisão visual for incerta, construir protótipo reversível no projeto ou descrever wireframe e critérios verificáveis. Não introduzir biblioteca de UI ou ferramenta de design externa automaticamente. Respeitar stack e padrões de componentes existentes.

Aplicar responsividade, acessibilidade e redução de movimento desde a construção, conforme `web.md`. Não usar apenas cor para transmitir estado. Testar conteúdo longo, zoom, teclado, formulário inválido e tamanhos de tela pertinentes ao produto.

## Validar conforme capacidade

Com browser: percorrer jornadas e comparar implementação com a direção definida; capturar evidência útil, sem dados privados. Sem browser: entregar componentes, tokens e critérios com inspeção/build disponíveis, marcando revisão visual/interativa como `NÃO EXECUTADO`. Screenshot ou protótipo não comprova usabilidade por usuários reais.

Registrar decisões visuais relevantes e pendências na especificação existente. Não produzir um design system genérico maior que o produto. Pesquisa, testes com usuários e aprovação de identidade ficam identificados como pendentes quando não ocorrerem.
