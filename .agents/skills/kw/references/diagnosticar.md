# Diagnóstico de bugs e regressões

1. Identificar sintoma exato, impacto, entrada, ambiente e último estado conhecido. Ler código para construir a reprodução; distinguir observação de hipótese.
2. Criar sinal que falhe pelo sintoma: teste, HTTP, CLI com fixture, navegador ou replay sanitizado. Registrar comando e resultado. Ausência de exceção não demonstra resultado correto.
3. Reduzir entrada e dependências mantendo a falha. Fixar relógio, seed e estado quando pertinente. Para flakiness, registrar amostra e taxa de reprodução, sem alegar determinismo.
4. Gerar hipóteses plausíveis com previsões refutáveis. Testar a mais informativa, uma variável por vez. Usar instrumentação dirigida e removê-la depois.
5. Para lentidão, medir baseline e perfilar antes de otimizar. Registrar ambiente e carga; não tratar medição de laboratório como promessa de experiência real.
6. Corrigir causa no escopo e criar regressão na interface que reproduz o padrão real. Reexecutar reprodução original e checks adjacentes.
7. Revisar diff, limpar instrumentação e relatar causa, prova e limites.

Sem reprodução, registrar tentativas e evidência faltante. Investigar por leitura é permitido, mas rotular hipótese e não anunciar correção comprovada. Solicitar apenas o dado ou acesso bloqueador, sem coletar segredos nem acessar produção por conta própria.

Se um patch não melhorar o sinal, não acumular correções especulativas. Reverter apenas a própria experiência isolada e reexaminar a hipótese. Não usar reset destrutivo ou limpar arquivos do usuário.

Adaptação do diagnóstico de Matt Pocock com limites de ambiente explícitos para o Cloud.
