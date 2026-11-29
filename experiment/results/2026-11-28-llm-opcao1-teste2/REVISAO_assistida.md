# Revisão assistida: texto do Ministral-3-14B (opção 1, teste 2), 40 páginas

Material: `A/review/REVIEW_pt.md` e `REVIEW_en.md` (5 documentos por língua, 4 páginas). Critério: regra 2 do ADR 0010 (nenhuma proposição além dos fatos declarados da página). Revisão feita por leitura, para conferência do autor; as caixas ao fim de cada página são para você marcar.

Convenções. Reformulação do mesmo fato não conta. "Limítrofe" = consequência imediata e explícita do fato, ou formalização dele (por exemplo, a fórmula de E[X] ou a prova pedida pela estrutura "derivation"); não entra nas contagens como violação. "Erro leve" = imprecisão que não muda o veredito. O veredito é o pior que a página merece, na ordem ERRO FACTUAL, FATO AUSENTE, VIOLA REGRA 2, OK.

## Resumo

Contagem por veredito (principal):

| veredito | pt | en | total |
|---|---|---|---|
| OK | 1 (limítrofe) | 0 | 1 |
| VIOLA REGRA 2 | 17 | 15 | 32 |
| ERRO FACTUAL | 2 | 5 | 7 |
| FATO AUSENTE | 0 | 0 | 0 |

Nenhum fato declarado sumiu. Um foi deformado em en (en-000 p3: o supremo aparece como "o maior número" que é cota superior). Das 40 páginas, só 1 é aceitável como está (pt-004 p4). Duas páginas pedidas como lista não atenderam a estrutura (en-000 p1, pt-003 p4), e a segunda ainda traz uma equação em destaque, o que a ADR 0010 proíbe.

Os 5 piores casos:

1. pt-001 p3 (Cauchy, list). Doze itens para um fato. Traz teorema do supremo, Banach, EDOs, "reta real completa", exemplo com pi, e a prova de que R é completo.
2. en-002 p2 (Expectation, list). Sete itens com TCL, inferência bayesiana, variância amostral, estatística robusta. Tem erro: atribui ao TCL a variância da média amostral que cai com n, e diz que a variância é útil em estatística robusta por causa dos outliers.
3. en-000 p3 (Supremum, derivation). Sete conjuntos como exemplo, caracterização por epsilon, unicidade. Tem erros: o supremo é chamado de "o maior número" que é cota superior, e a unicidade é atribuída à completude.
4. en-001 p3 (Cauchy, list). Define completude como "R contém todos os seus pontos limite" (errado), faz Bolzano-Weierstrass depender da convergência monótona ao contrário, e diz que o limite só é bem definido por causa da completude.
5. en-003 p3 (Gas laws, list). O exemplo "de 0 °C a 273,15 °C não dobraria o volume" está errado, porque isso é exatamente de 273,15 K a 546,3 K, ou seja, dobra. Além disso, traz Charles, Gay-Lussac, mecânica estatística e exemplos de laboratório.

Menções: pt-004 p1 e p2 e en-004 p3 (erros físicos e matemáticos), pt-003 p1 e p4 (várias leis vizinhas e fórmulas).

Padrões:

- Exemplos concretos: cerca de 24 das 40 páginas trazem exemplo não pedido. Os mais frequentes são o dado de seis faces com E = 3,5, Y = X² com X simétrico, A = (0,1) para o supremo, a sequência 1; 1,4; 1,41 para raiz de 2, 0 °C = 273,15 K, e oxigênio com nitrogênio.
- Leis vizinhas em gases: Dalton aparece em pt-000 p2, pt-003 p4, pt-004 p3, en-003 p4, en-004 p3. Boyle, Charles, Gay-Lussac e Avogadro aparecem em pt-003 p1 e p3, pt-004 p3, en-000 p2, en-003 p1 e p3, en-004 p3. A fórmula P_i = x_i P_total, que não é fato declarado, aparece em 5 páginas. Van der Waals e o fator Z aparecem em 4 (pt-003 p2, pt-004 p1, en-003 p2, en-004 p1).
- Teoremas e resultados de análise: completude e axioma do supremo (pt-000 p3, en-000 p3, en-001 p2), Bolzano-Weierstrass, TVI, TVE, ponto fixo de Banach, EDOs, integral de Riemann, TCL e lei dos grandes números.
- Fato de outra página do mesmo tópico: nos documentos rasos (pt-001 e en-001, com 1 fato por página), todas as 4 páginas repetem fatos das outras (R completo, Q incompleto, convergente implica Cauchy). Isso explica o `ANSWERED_ELSEWHERE` e quebra o `expect_pages`.
- Definições novas: covariância (pt-000 p1, en-000 p1, en-004 p4), desvio padrão, estimador, fração molar, espaço métrico, compressibilidade, ínfimo, máximo.
- Estrutura: "list" vira prosa com 2 itens finais ou parágrafos em item (nunca lista de fatos); "table" traz prosa longa antes e depois.
- Vazamentos de língua e de prompt em pt: "worth emphasizing" (pt-002 p3, pt-001 p4), "sufficientemente", e "não foi solicitada neste contexto" (pt-001 p4).
- Erros recorrentes: gases reais e mecanismo (pt-004 p1 diz que o gás ocupa "menos espaço" em alta pressão; en-004 p3 usa "consistência dimensional" e "energia do ponto zero" de forma errada), e frases de completude (pt-004 p2, en-001 p3, en-000 p3).

Comparação com o Gemini: o Gemini (`llm_test_2026-09-28`) quase só reformula os fatos em 4 a 8 sentenças e quase nunca acrescenta exemplo, lei vizinha ou teorema; o Ministral escreve textos várias vezes mais longos, com exemplos, leis vizinhas, teoremas e erros próprios, e só 1 das 40 páginas respeita a regra 2.

---

## PORTUGUÊS

### pt · doc 000 (dense) · p1 · Esperança · list
Veredito: **VIOLA REGRA 2**
- Exemplo: "lançar um dado de seis faces, a esperança do resultado é 3.5"; "Y = X² e X assume valores -1, 0, 1".
- Definição nova: "A covariância mede o grau em que duas variáveis se movem juntas" (sinal positivo e negativo).
- Afirmação nova: "uma medida objetiva e não subjetiva"; aplicações em regressão linear e componentes principais.
- Limítrofe: fórmula E[X] = soma x_i p_i; "ausência de relação linear".
- Fato de outro tópico: nenhum.
Erros de conteúdo: nenhum (Cov(X, X²) = 0 com {-1,0,1} equiprováveis está correto).
Fatos: ambos presentes.
[ ] concordo  [ ] discordo

### pt · doc 000 (dense) · p2 · Leis dos gases · table
Veredito: **VIOLA REGRA 2**
- Fato de outro tópico / lei vizinha: "lei de Dalton das pressões parciais" (pressão total = soma das parciais), no corpo e na tabela.
- Definição nova: "R é a constante universal dos gases ideais"; pressupostos do gás ideal (sem volume próprio, sem interações).
- Exemplo: oxigênio e nitrogênio no recipiente; atmosfera.
- Afirmação nova: "pressão parcial é uma extensão direta da lei dos gases ideais"; vale para gases não ideais sem interação química; desvios mínimos em CNTP; difusão e cinética gasosa.
- Limítrofe: aumentar T com n constante aumenta P.
Erros de conteúdo: a afirmação de que a pressão parcial é "extensão direta" da lei dos gases ideais é duvidosa (a definição é independente dela); pressão parcial "não exige gás ideal" com condição "não interajam quimicamente" é frouxa.
Fatos: ambos presentes.
[ ] concordo  [ ] discordo

### pt · doc 000 (dense) · p3 · Supremo · derivation
Veredito: **VIOLA REGRA 2** (com erro leve)
- Exemplo: A = (0,1), 2 também é cota superior; B = {x <= -1}, máximo e supremo coincidem.
- Definição nova: "máximo"; "ínfimo, que é o menor elemento de um conjunto de cotas superiores".
- Afirmação nova: o supremo pode não pertencer a A; "um conjunto pode ter infinitas cotas superiores".
- Fato de outro tópico (do mesmo): axioma da completude garante supremo de conjunto não vazio e limitado (fato declarado só em pt-002 p3).
- Afirmação nova: a propriedade permite definir limites, continuidade e integrais.
- Limítrofe: sup A = inf {cotas superiores}.
Erros de conteúdo: ínfimo definido como "menor elemento" do conjunto (é a maior cota inferior; coincide aqui, mas a definição dada é imprecisa).
Fatos: ambos presentes.
[ ] concordo  [ ] discordo

### pt · doc 000 (dense) · p4 · Sequências de Cauchy · derivation
Veredito: **VIOLA REGRA 2** (leve)
- Afirmação nova: a completude assegura que limites, derivadas e integrais estão bem definidos em R.
- Afirmação nova: a existência dessas sequências "reforça a necessidade de estender os racionais aos reais".
- Limítrofe: aproximações obtidas "truncando-se sua expansão decimal"; R "não possui buracos"; condição de Cauchy escrita com quantificadores.
Erros de conteúdo: nenhum grave (a ligação com derivadas é frouxa).
Fatos: os três presentes.
[ ] concordo  [ ] discordo

### pt · doc 001 (shallow) · p1 · Sequências de Cauchy · derivation
Veredito: **VIOLA REGRA 2**
- Fato de outra página: "em espaços métricos completos, toda sequência de Cauchy converge"; "em Q existem sequências de Cauchy que não convergem".
- Definição nova: espaço métrico (X, d); "quase-convergência".
- Afirmação nova: R^n com a métrica euclidiana é completo; completamentos constroem R a partir de Q.
- Exemplo: margem de erro 0,01 ou 10^-6.
Erros de conteúdo: nenhum.
Fatos: presente.
[ ] concordo  [ ] discordo

### pt · doc 001 (shallow) · p2 · Sequências de Cauchy · table
Veredito: **VIOLA REGRA 2**
- Fato de outra página: definição de Cauchy com epsilon; "em R, toda sequência de Cauchy converge".
- Afirmação nova (linha da tabela): "A incompletude de Q é evidenciada por sequências de Cauchy divergentes".
- Afirmação nova: R é "completo por definição"; a convergência monótona e o ponto fixo dependem da completude.
- Definição nova: o que "divergência" significa aqui.
Erros de conteúdo: "completo por definição" é impreciso; "divergentes" para sequências que só não convergem em Q é terminologia frouxa; "quaisquer dois termos subsequentes" enfraquece a definição para termos consecutivos.
Fatos: presente.
[ ] concordo  [ ] discordo

### pt · doc 001 (shallow) · p3 · Sequências de Cauchy · list
Veredito: **VIOLA REGRA 2** (um dos 5 piores)
- Fato de outra página: definição de Cauchy; Q incompleto; convergente implica Cauchy (implícito).
- Exemplo: sequência de reais que se aproxima de pi; sequência de racionais que aproxima raiz de 2.
- Teoremas: teorema do supremo implica a completude; Banach; existência de soluções de EDOs; R^n e espaços de funções completos.
- Definição nova: "reta real completa", espaço métrico completo (se e somente se).
- Afirmação nova: a prova de que R é completo usa o teorema do supremo.
Erros de conteúdo: "atinge um limite" (converge, não atinge); "espações" (typo); a notação "Q barra" para o completamento é não padrão.
Fatos: presente.
[ ] concordo  [ ] discordo

### pt · doc 001 (shallow) · p4 · Sequências de Cauchy · derivation
Veredito: **VIOLA REGRA 2** (leve)
- Fato de outra página: "toda sequência de Cauchy em R é convergente" (e ainda comenta "não foi solicitada neste contexto").
- Afirmação nova: a condição de Cauchy "é uma generalização da noção de convergência"; útil em análise numérica.
- Limítrofe: a prova com desigualdade triangular (é a derivação pedida).
Erros de conteúdo: matemática correta. Vazamento de prompt ("não foi solicitada neste contexto") e de língua ("worth emphasizing", "sufficientemente").
Fatos: presente.
[ ] concordo  [ ] discordo

### pt · doc 002 (dense) · p1 · Sequências de Cauchy · prose
Veredito: **VIOLA REGRA 2** (leve)
- Definição nova: Q "não é completo no sentido da análise".
- Afirmação nova: a incompletude "motivou a construção dos números reais"; se o conjunto for completo, o limite existirá; "fechado" em relação aos limites.
- Limítrofe: "nunca se estabiliza em um número racional exato".
Erros de conteúdo: nenhum grave ("aproximam de um valor limite, mas não atingem" é impreciso).
Fatos: ambos presentes.
[ ] concordo  [ ] discordo

### pt · doc 002 (dense) · p2 · Esperança · list
Veredito: **VIOLA REGRA 2**
- Exemplo: dado equilibrado com E[X] = 3,5.
- Afirmação nova: "em um dado, a variância será maior do que em uma moeda"; variância baixa indica resultados previsíveis.
- Afirmação nova: o quadrado "evita cancelamentos".
- Limítrofe: Var(X) = E[(X - mu)^2].
Erros de conteúdo: a comparação dado/moeda depende da codificação dos valores e não é justificada.
Fatos: ambos presentes.
[ ] concordo  [ ] discordo

### pt · doc 002 (dense) · p3 · Supremo · table
Veredito: **VIOLA REGRA 2** (forte)
- Afirmação nova: o supremo s satisfaz "para qualquer epsilon > 0, existe a em A tal que a > s - epsilon".
- Exemplo: A = (0,1), 2 como cota; {x < 1}; {x em Q com x² < 2} sem supremo em Q.
- Afirmação nova: o supremo define a norma de um espaço vetorial, a convergência e a existência de soluções de EDOs; "não depende da cardinalidade de A"; análogo ao ínfimo.
- Fato de outro tópico: nenhum além do mesmo tópico.
Erros de conteúdo: "o supremo é utilizado para definir a norma de um espaço vetorial" e "existência de soluções para equações diferenciais" são vagos a ponto de induzir erro; "worth emphasizing" (inglês).
Fatos: os três presentes.
[ ] concordo  [ ] discordo

### pt · doc 002 (dense) · p4 · Estimadores · derivation
Veredito: **VIOLA REGRA 2**
- Definição nova: estimador como "função da amostra" que aproxima um parâmetro; definição da média amostral.
- Afirmação nova: a média amostral também é consistente (não é fato declarado).
- Afirmação nova: um estimador pode ser não viesado sem ser consistente, ou consistente sem ser não viesado.
- Limítrofe: derivação de E[X barra] = mu (é a derivação pedida); consistência é assintótica.
Erros de conteúdo: "a não-viesagem refere-se à precisão do estimador" (isso é exatidão; precisão é variância).
Fatos: ambos presentes.
[ ] concordo  [ ] discordo

### pt · doc 003 (shallow) · p1 · Leis dos gases · table
Veredito: **VIOLA REGRA 2** (forte)
- Fato de outra página: temperatura em kelvin; desvios dos gases reais em alta pressão e baixa temperatura.
- Leis vizinhas: Boyle-Mariotte, Charles e Gay-Lussac ("P proporcional a 1/V", "V proporcional a T").
- Definição nova: tabela de símbolos e unidades; R = 8,314 J/(mol K) e 0,0821 L atm/(mol K); gás ideal com colisões elásticas.
- Afirmação nova: T mede a energia cinética média; "uma elevação de 1 K resulta em um aumento proporcional".
Erros de conteúdo: R "derivado da teoria cinética dos gases" e depois "derivada experimentalmente" (contradição); "aumento proporcional" para 1 K é impreciso.
Fatos: presente.
[ ] concordo  [ ] discordo

### pt · doc 003 (shallow) · p2 · Leis dos gases · derivation
Veredito: **VIOLA REGRA 2**
- Lei vizinha: equação de van der Waals completa, com o significado de a e b.
- Afirmação nova: o mecanismo (volume molecular, forças atrativas, energia cinética menor); o gás tende a se condensar perto do ponto de liquefação.
- Aplicações: motores de combustão, liquefação industrial.
Erros de conteúdo: a equação de van der Waals está correta; a explicação de que em alta pressão as forças atrativas reduzem a pressão efetiva é simplificada.
Fatos: presente.
[ ] concordo  [ ] discordo

### pt · doc 003 (shallow) · p3 · Leis dos gases · list
Veredito: **VIOLA REGRA 2** (erro leve)
- Leis vizinhas: Charles e Gay-Lussac; "unificadas na equação geral".
- Exemplo: 0 °C = 273,15 K; regra de conversão somando 273,15.
- Afirmação nova: a escala Kelvin "foi desenvolvida para evitar ambiguidades"; no zero absoluto "não há movimento molecular".
Erros de conteúdo: a equação é chamada de "lei combinada dos gases" e dita relacionar "três variáveis"; "um grau Kelvin"; "não há movimento molecular" no zero absoluto é simplificação física.
Fatos: presente.
[ ] concordo  [ ] discordo

### pt · doc 003 (shallow) · p4 · Leis dos gases · list (NÃO atendida)
Veredito: **VIOLA REGRA 2** (forte)
- Lei vizinha: lei de Dalton; fração molar com P_A = x_A P_total (equação em destaque, o que a estrutura proíbe).
- Exemplo: oxigênio e nitrogênio; hélio e CO2; PaO2 em oxigenoterapia; engenharia química.
- Afirmação nova: a pressão parcial independe das propriedades químicas dos outros gases; vale para gases ideais.
Erros de conteúdo: nenhum grave.
Fatos: presente.
Estrutura: pedida lista, entregue prosa com 4 itens e uma equação em destaque.
[ ] concordo  [ ] discordo

### pt · doc 004 (dense) · p1 · Leis dos gases · prose
Veredito: **ERRO FACTUAL**
- Exemplo: oxigênio, nitrogênio e hidrogênio em CNTP.
- Lei vizinha: equação de van der Waals.
- Afirmação nova: a lei ideal é uma base para misturas e reações; "o desvio não invalida a lei".
Erros de conteúdo: "reduz o volume efetivo disponível para o movimento, fazendo com que o gás ocupe menos espaço do que o previsto" para alta pressão (non sequitur; em alta pressão o volume molecular faz Z > 1 e o gás ocupa mais, não menos).
Fatos: ambos presentes, mas o mecanismo do segundo foi deformado.
[ ] concordo  [ ] discordo

### pt · doc 004 (dense) · p2 · Sequências de Cauchy · table
Veredito: **ERRO FACTUAL**
- Fato de outro tópico: nenhum; mas a recíproca em espaços arbitrários e a construção de R por classes de equivalência de Cauchy são novas.
- Afirmação nova: "a completude de R" é ponto de partida para a integral de Riemann e a convergência uniforme; espaços de funções e de Hilbert.
Erros de conteúdo: "a completude é uma propriedade topológica forte" (completude é métrica, não topológica; (0,1) e R são homeomorfos); "sequências 'crescentes' que não possam ser completadas" é impreciso.
Fatos: ambos presentes.
[ ] concordo  [ ] discordo

### pt · doc 004 (dense) · p3 · Leis dos gases · derivation
Veredito: **VIOLA REGRA 2** (erro leve)
- Lei vizinha: Dalton, Charles, Gay-Lussac.
- Afirmação nova: P_i = x_i P_total (equação em destaque com fração molar).
- Afirmação nova: cada gás se comporta independentemente; aplicações em engenharia química, medicina respiratória e ambiental.
Erros de conteúdo: a definição de pressão parcial é apresentada como a "Lei de Dalton" (a lei de Dalton é a soma das parciais); "a escala Celsius não considera o zero absoluto" é frouxo.
Fatos: ambos presentes.
[ ] concordo  [ ] discordo

### pt · doc 004 (dense) · p4 · Esperança · prose
Veredito: **OK** (limítrofe)
- Limítrofe: "sua covariância é necessariamente zero, pois a ocorrência de uma não influencia"; "sem correlação linear"; dependências "não lineares ou condicionais".
- Afirmação nova leve: a esperança "pode ser estendida a contextos mais complexos" (fraco).
Erros de conteúdo: "estendida ... como a definição da variância" é conceitualmente confuso, sem ser falso.
Fatos: os três presentes.
[ ] concordo  [ ] discordo

---

## ENGLISH

### en · doc 000 (dense) · p1 · Expectation · list (NÃO atendida)
Veredito: **VIOLA REGRA 2**
- Definição nova: covariância ("measures the degree to which two random variables vary together").
- Exemplo: Y = X² com X simétrico; regressão com "zero covariance between predictors and the error term".
- Afirmação nova: a regressão "does not guarantee that the predictors are independent".
- Limítrofe: E[X] = soma x_i p_i; "outcomes with higher probabilities contribute more".
Erros de conteúdo: nenhum.
Fatos: ambos presentes. Estrutura: pedida lista, entregue prosa com 2 itens.
[ ] concordo  [ ] discordo

### en · doc 000 (dense) · p2 · Gas laws · table
Veredito: **VIOLA REGRA 2**
- Lei vizinha: Boyle ("pressure and volume are inversely proportional") e Charles derivados da lei ideal.
- Afirmação nova: P_i = chi_i P_total na tabela (coluna "Mathematical Representation").
- Definição nova: "universal gas constant"; suposições do gás ideal.
- Aplicações: fisiologia respiratória, gases de efeito estufa, motores, ventiladores.
- Afirmação nova: "predict gas behavior with mathematical certainty" (exagero).
Erros de conteúdo: nenhum grave.
Fatos: ambos presentes.
[ ] concordo  [ ] discordo

### en · doc 000 (dense) · p3 · Supremum · derivation
Veredito: **ERRO FACTUAL** (um dos 5 piores)
- Exemplos: {1,2,3}, B, C (x² < 1), D, E, F, G (sete conjuntos).
- Definição nova: "bounded above"; sup A = inf das cotas superiores.
- Afirmação nova: para todo epsilon existe a > sup A - epsilon; "the supremum is unique if it exists".
- Fato de outra página: propriedade da completude de R.
Erros de conteúdo: "it is the greatest number that satisfies the condition of being an upper bound" (deforma o fato: o supremo é o menor); a unicidade é atribuída à completude (vem da definição; a completude dá a existência).
Fatos: o segundo foi deformado em uma frase.
[ ] concordo  [ ] discordo

### en · doc 000 (dense) · p4 · Cauchy sequences · derivation
Veredito: **VIOLA REGRA 2** (erro leve)
- Afirmação nova: R "is closed under limits"; as sequências de Cauchy do tipo "chasing a limit outside the rationals".
- Teorema: "The rationals are dense in R" e "this density does not imply completeness".
- Exemplo: R acomoda sqrt 2, pi e e.
Erros de conteúdo: "refining the approximation reduces the difference between successive terms" como justificativa de Cauchy (termos sucessivos não bastam em geral); "sparse enough" para os racionais (são densos).
Fatos: os três presentes.
[ ] concordo  [ ] discordo

### en · doc 001 (shallow) · p1 · Cauchy sequences · derivation
Veredito: **VIOLA REGRA 2**
- Definição nova: convergência de (a_n) para L (com epsilon e N).
- Fato de outra página: "every convergent sequence is Cauchy"; "in R or C the Cauchy condition is both necessary and sufficient"; completude.
- Exemplos: oscilação entre dois valores; crescimento sem limite.
- Afirmação nova: a cauda cabe numa bola de raio epsilon ("epsilon-ball around some point").
Erros de conteúdo: "no two terms ... separated by more than epsilon" (a definição é menor que).
Fatos: presente.
[ ] concordo  [ ] discordo

### en · doc 001 (shallow) · p2 · Cauchy sequences · table
Veredito: **VIOLA REGRA 2** (erro leve)
- Fato de outra página: definição de Cauchy; R completo.
- Exemplo: "1, 1.4, 1.41, 1.414, 1.4142".
- Teoremas: TVI e TVE dependem da completude; R construído como classes de equivalência de Cauchy.
- Afirmação nova: aproximações racionais podem causar imprecisões em análise numérica.
Erros de conteúdo: "every bounded sequence has a least upper bound" (supremo de conjunto, não de sequência).
Fatos: presente.
[ ] concordo  [ ] discordo

### en · doc 001 (shallow) · p3 · Cauchy sequences · list
Veredito: **ERRO FACTUAL** (um dos 5 piores)
- Fato de outra página: definição de Cauchy; Q não completo.
- Teoremas: Bolzano-Weierstrass, convergência monótona; definição epsilon-delta de continuidade; convergência uniforme.
- Afirmação nova: R definido como completamento de Q.
Erros de conteúdo: "Completeness means that R contains all its limit points" (definição errada); "every bounded monotone sequence converges, a result that relies on the Bolzano-Weierstrass theorem" (dependência invertida); "the ability to discuss such limits ... is a direct consequence of completeness" (exagero: limites existem sem completude).
Fatos: presente.
[ ] concordo  [ ] discordo

### en · doc 001 (shallow) · p4 · Cauchy sequences · derivation
Veredito: **VIOLA REGRA 2** (leve)
- Fato de outra página: "in R, the completeness ... ensures that every Cauchy sequence converges".
- Afirmação nova: a recíproca não vale em espaços métricos gerais.
- Limítrofe: a prova com desigualdade triangular (é a derivação pedida).
Erros de conteúdo: nenhum.
Fatos: presente.
[ ] concordo  [ ] discordo

### en · doc 002 (dense) · p1 · Cauchy sequences · prose
Veredito: **VIOLA REGRA 2** (leve)
- Exemplo: "1, 1/2, 1/3, 1/4 converging to 0"; sequência 1, 1.4, 1.41.
- Fato de outra página: R completo, com todo limite de Cauchy; densidade de Q em R.
- Afirmação nova: "gap" nos racionais que R preenche.
Erros de conteúdo: nenhum.
Fatos: ambos presentes.
[ ] concordo  [ ] discordo

### en · doc 002 (dense) · p2 · Expectation · list
Veredito: **ERRO FACTUAL** (um dos 5 piores)
- Teoremas: lei dos grandes números, TCL, inferência bayesiana, trade-off viés-variância.
- Definição nova: desvio padrão; assimetria e curtose; variância amostral s²; distribuições contínuas com integrais.
- Fato de outro tópico: "the sample mean serves as an unbiased estimator" (tópico estimadores).
- Aplicações: Markov, filas, análise de decisão, controle de qualidade.
- Afirmação nova: "variance is a nonlinear measure"; "additivity under independence".
Erros de conteúdo: "the variance of a sample mean decreases ... a principle formalized in the Central Limit Theorem" (o TCL trata da forma da distribuição, não é isso); "variance ... useful ... in robust statistics" (estatística robusta evita a variância por causa dos outliers).
Fatos: ambos presentes.
[ ] concordo  [ ] discordo

### en · doc 002 (dense) · p3 · Supremum · table
Veredito: **VIOLA REGRA 2**
- Exemplos: {1,2,3} com 4 e 3,5 como cotas; {x em Q com x² < 2} limitado por 2 sem supremo em Q.
- Afirmação nova: o inf é o negativo do sup dos negativos.
- Afirmação nova: a completude permite provar limites, raízes de funções contínuas e convergência; integral de Riemann.
Erros de conteúdo: nenhum.
Fatos: os três presentes.
[ ] concordo  [ ] discordo

### en · doc 002 (dense) · p4 · Estimators · derivation
Veredito: **VIOLA REGRA 2**
- Definição nova: estimador como "a rule or function"; média amostral como soma dividida por n.
- Afirmação nova: lei dos grandes números com variância finita implica que a média amostral converge; a consistência não exige ausência de viés e vice-versa; estimadores viesados podem ser consistentes.
- Limítrofe: derivação de E[X barra] = mu (assumindo i.i.d.).
Erros de conteúdo: "behaves well ... in the short term" para o viés é interpretação frouxa; condição de variância finita é suficiente, não necessária.
Fatos: ambos presentes.
[ ] concordo  [ ] discordo

### en · doc 003 (shallow) · p1 · Gas laws · table
Veredito: **VIOLA REGRA 2** (forte)
- Fato de outra página: desvios de gases reais; temperatura em kelvin.
- Leis vizinhas: Boyle (derivada fixando n e T) e Charles.
- Exemplos: 22,4 litros por mol em STP; reduzir o volume pela metade dobra a pressão.
- Definição nova: R = 8,314 J/(mol K); moléculas como "point masses".
Erros de conteúdo: "This relationship is expressed mathematically as:" é seguido de tabela, não da equação.
Fatos: presente.
[ ] concordo  [ ] discordo

### en · doc 003 (shallow) · p2 · Gas laws · derivation
Veredito: **VIOLA REGRA 2**
- Definição nova: fator de compressibilidade Z = PV/(nRT); "Z typically exceeds 1" em alta pressão.
- Lei vizinha: equação de van der Waals e o significado de a e b; ponto crítico.
- Afirmação nova: vapor d'água desvia mais que gases nobres.
- Aplicações: liquefação, motores.
Erros de conteúdo: nenhum grave.
Fatos: presente.
[ ] concordo  [ ] discordo

### en · doc 003 (shallow) · p3 · Gas laws · list
Veredito: **ERRO FACTUAL** (um dos 5 piores)
- Leis vizinhas: Charles e Gay-Lussac.
- Exemplos: 25 °C = 298,15 K; conversões Celsius/Fahrenheit; 273,15 K para 546,3 K dobra o volume.
- Afirmação nova: "derived from statistical mechanics"; aplicações em laboratório e engenharia.
Erros de conteúdo: o contraexemplo "from 0 °C to 273.15 °C the volume would not double" está errado, pois isso é de 273,15 K para 546,3 K e dobra o volume.
Fatos: presente.
[ ] concordo  [ ] discordo

### en · doc 003 (shallow) · p4 · Gas laws · list
Veredito: **VIOLA REGRA 2**
- Lei vizinha: lei de Dalton; teoria cinética molecular.
- Afirmação nova: P_i = x_i P_total e a definição de fração molar.
- Exemplos: ar seco com 78% de nitrogênio e 21% de oxigênio; fisiologia respiratória.
- Afirmação nova: vale só para gases que não reagem entre si.
Erros de conteúdo: "depends solely on its concentration and the total pressure, not on the presence of other gases" é circular (a fração molar já depende dos outros gases).
Fatos: presente.
[ ] concordo  [ ] discordo

### en · doc 004 (dense) · p1 · Gas laws · prose
Veredito: **VIOLA REGRA 2** (erro leve)
- Definição nova: suposições do gás ideal (volume desprezível, sem forças).
- Lei vizinha: van der Waals citada.
- Afirmação nova: o mecanismo (volume molecular em alta pressão, energia cinética em baixa temperatura); aplicações em motores e refrigeração.
Erros de conteúdo: "the kinetic energy of the gas molecules decreases, leading to stronger intermolecular forces" (as forças não ficam mais fortes; o efeito delas pesa mais).
Fatos: ambos presentes.
[ ] concordo  [ ] discordo

### en · doc 004 (dense) · p2 · Cauchy sequences · table
Veredito: **VIOLA REGRA 2**
- Derivação extra: prova de "convergent implies Cauchy" com desigualdade triangular (a estrutura é tabela, não derivação).
- Afirmação nova: vale em qualquer espaço métrico; o conjunto das sequências de Cauchy em Q é maior que Q.
- Fato de outro tópico: R como completamento de Q (afirmação nova).
Erros de conteúdo: a linha da tabela diz "This is the definition of a Cauchy sequence", o que dá a conclusão como definição (a prova só vem depois).
Fatos: ambos presentes.
[ ] concordo  [ ] discordo

### en · doc 004 (dense) · p3 · Gas laws · derivation
Veredito: **ERRO FACTUAL** (leve)
- Leis vizinhas: Boyle, Charles, Avogadro; lei de Dalton.
- Afirmação nova: P_i = chi_i P_total; P_i V = n_i R T com demonstração de consistência; teoria cinética.
- Exemplo: resfriar de 20 °C a 0 °C; nitrogênio e oxigênio em concentrações iguais.
Erros de conteúdo: "Absolute temperature ensures that the equation remains dimensionally consistent" (a consistência dimensional não depende da escala); "accounts for the zero-point energy where molecular motion would theoretically cease" (a energia de ponto zero é o oposto: não é nula).
Fatos: ambos presentes.
[ ] concordo  [ ] discordo

### en · doc 004 (dense) · p4 · Expectation · prose
Veredito: **VIOLA REGRA 2**
- Definição nova: desvio padrão ("returns to the original units"); covariância ("measures how two random variables vary together").
- Exemplo: X uniforme em [-1, 1], Y = X², E[XY] = E[X³] = 0.
- Afirmação nova: usada em testes de hipóteses e machine learning.
- Limítrofe: E[X] = soma x_i p_i; variância não negativa; "knowing the value of one provides no information about the other".
Erros de conteúdo: nenhum (o exemplo com X³ está correto).
Fatos: os três presentes.
[ ] concordo  [ ] discordo
