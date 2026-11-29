# Pré-registro da fase 2a (rascunho)

Data: 2026-11-27, revisto em 2026-11-28. Estado: rascunho, para revisão antes de qualquer execução. Vale a partir do commit que o versionar, e nenhum corpus confirmatório é gerado antes desse commit. A mudança de métrica em relação ao roadmap e as decisões de 2026-11-28 estão registradas na [decisão 0017](../decisions/0017-a-fase-2a-le-o-fato-e-pre-registra-o-protocolo.md).

Siglas: B (segmentação por tópico com o satélite: cada tópico vira um micro-documento), C (chunks fixos com `top_k` escolhido para caber no orçamento de tokens de B), F (a página como unidade, com o mesmo seletor e o mesmo orçamento de B), S0 (satélite sem ajuste), S1 (satélite treinado em sintético com rótulo exato), S2 (auto-destilação de S0), S3 (satélite treinado em fronteiras humanas de seção, fora desta fase). "Oracle" é B com as fronteiras do esqueleto do gerador. "Seletor lexical" é o piso lexical de B e F; "seletor do satélite" é `--selector laya`, o satélite sem ajuste escolhendo as unidades; "cross-encoder" é `--selector ce:…`, o reranker da decisão 0012 escolhendo as unidades.

## 1. A pergunta

Os sinais de B − C e de B − F medidos em 2026-11-27 (adendo da decisão 0016) se repetem em documentos novos, e em que granularidade de segmentação mudam de sinal. A 2a não pergunta se o satélite aprendeu (isso é 2b) nem mede factualidade de resposta gerada.

## 2. Métricas

**Confirmatórias.** Três métricas, cada uma com a sua família de Holm (seção 6):

- `fact_rr`: o inverso da posição do primeiro trecho enviado cujo texto carrega, palavra por palavra (sem diferença de caixa nem de espaços), a frase de um fato declarado da pergunta, venha de qualquer documento (decisão 0016). Lida **só sobre as perguntas factuais**, sem as multi-hop (n = 227 no c2 e 233 no c3). Nelas C está no teto: `fact_rr` = 1,000 em todas as perguntas factuais de todas as execuções do piloto (oracle com os dois seletores, S0, S1 e S2, em c2 e c3), porque a pergunta do template traz o fato quase literalmente e a busca híbrida de C sempre põe em primeiro o chunk que o carrega. Por isso B − C nessa família é um teste de não inferioridade (seções 6 e 7).
- `contained_rr` (decisão 0013): o inverso da posição do primeiro trecho enviado que carrega uma página esperada, lendo todas as páginas dele. Lida sobre as mesmas perguntas factuais. Aqui C não está no teto: nas mesmas execuções, C tem `contained_rr` = 1 em só 24 das 227 perguntas factuais do c2 e 24 das 233 do c3 (média de 0,19 a 0,28), então B − C continua bilateral nesta família.
- `fact_set_rr`: o inverso da posição do trecho que completa os dois fatos, **só sobre as perguntas multi-hop** (25 no c2, 28 no c3). É a única leitura confirmatória das multi-hop, e tem poder baixo (seção 9).

**Quando `fact_rr` e `contained_rr` discordam, a leitura final é a de `fact_rr`.** As duas medem coisas diferentes no corpus template, porque o banco de fatos é comum: `fact_rr` dá crédito ao fato achado em outro documento, e `contained_rr` dá crédito a um trecho da página esperada que não carrega o fato. Por isso o relatório traz uma **tabela de discordâncias pré-registrada**, célula a célula: para cada uma das 12 células confirmatórias (seção 5), a leitura (seção 7) e a diferença em cada métrica e, por braço (B e o braço comparado) e pergunta factual, as perguntas em que as duas métricas creditam posições diferentes (`fact_rr` ≠ `contained_rr`), contadas por causa:

1. **(a) fato achado fora da página esperada**: `fact_rr` > `contained_rr`, isto é, um trecho que carrega a frase do fato vem antes de qualquer trecho com a página esperada (de outro documento, porque o banco de fatos é comum, ou de outra página do mesmo);
2. **(b) página sem a frase**: `contained_rr` > `fact_rr`, isto é, um trecho com a página esperada vem antes de qualquer trecho que carregue a frase inteira (inclui o pedaço cortado pelo orçamento `truncate`, seção 4).

Com só as duas posições gravadas no relatório, as duas causas cobrem toda discordância; a causa (a) não separa outro documento de outra página do mesmo documento.

**Leituras compatíveis.** As leituras de uma célula diferem entre as métricas quando não são iguais nem compatíveis. Nas células B − C, `fact_rr` tem leitura de não inferioridade e `contained_rr` bilateral (seção 7), e o mapa é fixado aqui: "B não inferior" é compatível com "B acima" e com "equivalente"; "inferioridade não descartada" é compatível com "B abaixo" e com "inconclusiva". Qualquer outro par de leituras distintas conta como leitura diferente.

A tabela sai de `scripts/confirm_2a.py` e entra no relatório mesmo quando não há discordância, para mostrar que não há.

**Exploratória.** `set_rr`, com intervalo e sem teste.

**Descritiva.** `fact_hit` (1 quando algum trecho enviado carrega o fato, 0 quando nenhum carrega), como diz o adendo da 0016: foi escolhida depois de ver os resultados, entra com intervalo e sem teste.

**Gravadas e não lidas.** `page_rr`, `coverage`, `vendi` e `mean_sent_tokens` continuam nos relatórios. `mean_sent_tokens` é o controle de manipulação do orçamento (seção 4).

**Sensibilidade fixada agora.** `fact_rr` sobre todas as perguntas que declaram fatos, factuais e multi-hop, como `aggregate` a calcula (`fact_mrr`, n = 252 no c2 e 261 no c3). No piloto ela muda uma leitura: B − C com o seletor do satélite e o oracle é +0,049 sobre todas as perguntas e −0,004 só nas factuais; a diferença inteira vem das 53 multi-hop (+0,52 nelas, nos dois corpora).

## 3. Amostra e sementes

**Unidade de amostragem: o catálogo de 40 documentos.** Todo braço recupera do corpus inteiro, então os outros documentos do catálogo fazem parte da dificuldade de cada pergunta (o mesmo fato aparece em 2 a 13 outros documentos, decisão 0016). Um corpus de 200 documentos num catálogo só é outro instrumento, com cinco vezes mais distratores. Por isso a amostra cresce em catálogos de 40, e não num corpus maior; o catálogo de 200 entra como ablação (seção 8.4).

Os autores consideram 40 documentos o regime mais realista para o uso real. Isso é juízo dos autores, não dado de uso: não há medida de quantos documentos um usuário tem num catálogo.

**Piloto (já visto, não confirmatório).** c2 (semente 20260915, regra `unique-topics`) e c3 (semente 20261121), 80 documentos, e c1 (os documentos de c2 com a regra `adjacent`) como registro. As hipóteses da 2a saíram da leitura deles, então eles estimam variâncias (seção 9) e entram no relatório como replicação, nunca no teste confirmatório.

**Confirmatório: cinco corpora novos de 40, 200 documentos.** Sementes 20261201, 20261202, 20261203, 20261204 e 20261205, fixadas aqui. O comando é o de c2 com outra semente:

```bash
python -m ai_librarian corpus --out runs/c2a_<semente> --n 40 --seed <semente> --density mixed --pages 4   # regra unique-topics, writer template-1
python scripts/multi_hop_labels.py runs/c2a_<semente>                                                   # antes de ler qualquer linha multi-hop
```

O `bank_sha256` de cada manifesto tem de ser `e089703a…` (o dos três corpora de 2026-11-27); outro valor para a rodada. Um corpus sem nenhuma pergunta multi-hop continua nas famílias de `fact_rr` e `contained_rr` e fica fora da de `fact_set_rr`, e isso é relatado.

**Cinco por padrão, três como piso.** Se o custo da fase 2c não comportar cinco, o mínimo é três (20261201 a 20261203, 120 documentos). A escolha é decidida por escrito, com base no custo estimado da 2c, e commitada antes de gerar o primeiro corpus confirmatório; depois disso não muda. O poder correspondente está na seção 9, e a regra de sinal estável (seção 7) muda com o número.

**Ablação: um catálogo de 200.** Semente 20261206, gerado com o mesmo comando e `--n 200`, mesma conferência de `bank_sha256` e mesmo `multi_hop_labels.py` (seção 8.4).

**Corpora que não entram na avaliação.** `runs/dev` (semente 202) escolheu pergunta, temperatura e limiar dos três checkpoints e só serve à grade de limiar (seção 8.1). `runs/train` (semente 101, 200 documentos) não entra: ver a seção 9.4.

**Outras sementes.** Bootstrap: 20260915 (`DEFAULT_SEED`). Empates do piso lexical: `TIE_SEED` 20260915. Checkpoints: `runs/sat/s0`, `s1`, `s2` reajustados em 2026-11-28 no commit `7cbb56b` com os comandos de 2026-11-20 e a semente de ajuste 20260915 (decisão 0018); S0 tem o mesmo limiar que o da fase 1 (0,5658), S1 e S2 têm outros. Nenhum ajuste novo depois desse.

**Onde estão os checkpoints e os corpora.** `runs/sat/s0`, `s1`, `s2`, `runs/dev` e `runs/train` não estão no git público. Os checkpoints da fase 1, de 2026-11-20, e o commit e9cea28 em que o ajuste deles rodou não foram encontrados (decisão 0018). Os checkpoints reajustados e os corpora `runs/dev` e `runs/train` se regeneram pelo commit 7cbb56b, com os comandos de 2026-11-20 (decisão 0018: o reajuste saiu idêntico em duas máquinas).

## 4. Configuração fixa

Provedores da decisão 0012 nas revisões gravadas (`EMB` e `RER` do README de 2026-11-27), cache de provedores da rodada de 2026-11-27, `top_k` 5 em B, `--context-model section` em C.

**Orçamento exato.** Nas células confirmatórias C e F rodam com `--exact-budget truncate`: o prefixo de chunks que cabe e, depois, o próximo chunk cortado na última palavra que ainda cabe, de modo que nunca passam de B e ficam a menos de uma palavra dele. As métricas comparam texto, então o pedaço cortado só ganha crédito em `fact_rr` se contiver a frase inteira do fato; um fato cortado ao meio não é crédito. Em `contained_rr` o pedaço cortado conta se carregar a página esperada, mesmo sem a frase, e é uma das causas da tabela de discordâncias (seção 2).

As outras duas regras são ablação (seção 8.2): a de 2026-11-27 (só chunks inteiros, de 3% a 15% abaixo de B), como ligação com a fase 1, e `fill` (os chunks seguintes que cabem inteiros, sem cortar). `fill` fica marcada nos relatórios porque altera a ordem do ranking: pula o chunk que não cabe e envia um de posição pior no lugar, então a lista enviada deixa de ser um prefixo do ranking do seletor.

**Controle de manipulação.** Em cada célula confirmatória, a média de `sent_tokens` de C e de F fica entre 98% e 100% da de B, e nenhuma pergunta passa de B. Uma célula que falhe é relatada como falha de instrumento e não é lida.

Os relatórios gravam `code_commit` limpo (sem `+dirty`); um relatório `+dirty` não entra na análise confirmatória.

`scripts/confirm_2a.py` confere as três condições em cada corpus, para cada célula confirmatória e cada ponto de curva confirmatória, separadamente para B − C (o relatório de C) e B − F (o de F); um `sent_tokens` ou um `code_commit` ausente conta como falha. Uma célula reprovada vira **falha de instrumento**: sai das três famílias, não recebe leitura, e Holm roda sobre as células que restam, com aviso; ela é listada no relatório com o corpus e o motivo. Uma curva com um ponto reprovado sai do Holm das curvas. Na regra de chunks inteiros, que é ablação e fica de 3% a 15% abaixo de B por construção, a faixa de 98% a 100% não se aplica.

## 5. Comparações confirmatórias

**Doze células por métrica confirmatória**: {B − C, B − F} × {oracle, S0, S2} × {seletor lexical, seletor do satélite}, cada uma no limiar do próprio checkpoint, os reajustados em 2026-11-28 ([decisão 0018](../decisions/0018-a-fase-2a-usa-os-checkpoints-reajustados.md): S0 0,5658, igual ao da fase 1; S2 0,4616, era 0,4697), `top_k` 5 e orçamento exato `truncate`. Quatro delas (S0 e S2 com o seletor do satélite) nunca rodaram; o adendo da 0016 registra que o satélite como segmentador e como seletor ao mesmo tempo não foi medido.

**S1 é descritivo.** S1 (limiar 0,7993 no checkpoint reajustado, decisão 0018; era 0,0673 na fase 1) roda em todas as células, ablações e varreduras, ao lado dos outros, mas fica fora das famílias de Holm, sem teste e sem leitura de decisão (seção 7), e o texto não afirma achado confirmado sob S1. O motivo: S1 reproduz o oracle no template (no piloto, B sob S1 fica a menos de 0,002 de B sob o oracle em `fact_rr`, contra C e contra F), então as células de S1 repetiriam as do oracle e gastariam multiplicidade sem pergunta nova.

**B − C em `fact_rr` é de não inferioridade (Q21).** Como C tem `fact_rr` = 1,000 em toda pergunta factual do template (seção 2), B − C nessa métrica nunca é positivo, e "B supera C" não tem como sair dela; B − C = `fact_rr` de B − 1. As 6 células B − C da família `fact_rr` são testadas como não inferioridade unilateral, H0: B − C ≤ −δ contra H1: B − C > −δ, com δ = 0,05 (seções 6 e 7); as 6 células B − F da mesma família continuam bilaterais. Em `contained_rr` e `fact_set_rr`, B − C continua bilateral. No template, a pergunta "B supera C?" só tem resposta nas multi-hop (`fact_set_rr`), com poder baixo; a resposta que interessa fica para o corpus escrito por LLM (2b), onde a pergunta não cita o fato.

Direção esperada pelo piloto, só para o relatório dizer se repetiu (os testes são bilaterais, exceto B − C em `fact_rr`, de não inferioridade). `fact_rr` e `contained_rr` só nas factuais, `fact_set_rr` só nas multi-hop:

| célula | B − C `fact_rr` | B − C `contained_rr` | B − C `fact_set_rr` | B − F `fact_rr` | B − F `contained_rr` | B − F `fact_set_rr` |
|---|---|---|---|---|---|---|
| oracle, lexical | −0,260 | −0,132 | +0,057 | +0,210 | +0,040 | +0,023 |
| S0, lexical | −0,132 | −0,033 | +0,007 | +0,380 | +0,101 | −0,021 |
| S2, lexical | −0,100 | −0,039 | +0,048 | +0,406 | +0,097 | +0,028 |
| oracle, satélite | −0,004 | −0,052 | +0,131 | +0,054 | +0,015 | +0,073 |
| S0 e S2 com o satélite | sem medida | sem medida | sem medida | sem medida | sem medida | sem medida |

(média ponderada por pergunta de c2 e c3, calculada por `scripts/power_2a.py`, coluna `diff (pooled)`. O oracle e S0 vêm de `experiment/results/2026-11-27-corpus-regra-multi-hop` (c2) e `-corpus-segunda-semente` (c3); S2 vem de `experiment/results/2026-11-28-piloto-checkpoints-reajustados/c2` e `/c3`, com o checkpoint reajustado da decisão 0018; com o de 2026-11-20 a linha de S2 era −0,114, −0,043, +0,046, +0,401, +0,096, +0,026.) No piloto, `fact_rr` e `contained_rr` têm o mesmo sinal nas oito células medidas; a discordância de sinal que motivou a troca de métrica (decisão 0017) estava nas multi-hop. Em `fact_rr`, B − C fica abaixo de −δ em três das quatro células medidas (−0,260, −0,132, −0,100); só com o seletor do satélite e o oracle (−0,004) o piloto é compatível com não inferioridade.

## 6. Estatística

**Unidade do bootstrap: o documento** (decisão 0016), estratificado por corpus: cada reamostra sorteia, dentro de cada corpus confirmatório, tantos documentos quantos ele tem, com reposição, e faz a média das diferenças de todas as perguntas sorteadas. A estratificação mantém cada catálogo do tamanho que ele tem; é a extensão direta de `paired_bootstrap(groups=...)` para vários corpora e é escrita em `scripts/confirm_2a.py` antes da rodada.

**Reamostras.** 50 000 nas 36 células confirmatórias (12 por família, três famílias; com 10 000, o erro de Monte Carlo de um p perto de 0,003 é de cerca de 18% dele; com 50 000, de 8%) e nas 8 curvas confirmatórias (seção 8.1), 10 000 em todo o resto, inclusive as células e curvas de S1. Semente 20260915.

**Teste e multiplicidade.** O p bilateral de cada célula é 2 · min(P*(Δ ≤ 0), P*(Δ ≥ 0)) na distribuição bootstrap, com piso 1/n_boot. Nas 6 células B − C da família `fact_rr` (seção 5) o p é o unilateral de não inferioridade, P*(Δ ≤ −δ), com o mesmo piso e sem fator 2; ele entra no mesmo Holm da família, junto com os p bilaterais das 6 células B − F. Há três famílias de células, cada uma com taxa de erro por família de 0,05 e correção de Holm sobre as suas 12 células: a de `fact_rr` (perguntas factuais), a de `contained_rr` (as mesmas perguntas) e a de `fact_set_rr` (perguntas multi-hop). Elas não se corrigem entre si; a regra que as une é a da seção 2 (quando `fact_rr` e `contained_rr` discordam, vale `fact_rr`). O Holm dos p de TOST (equivalência, seção 7) roda só sobre as células bilaterais de cada família: na de `fact_rr`, sobre as 6 células B − F, porque a equivalência não se aplica às 6 de não inferioridade; nas outras duas, sobre as 12. A quarta família é a das oito curvas de granularidade (seção 8.1). O intervalo percentil de 95% sem ajuste é impresso ao lado, como hoje, e o por pergunta é gravado como registro.

**Sensibilidade ao catálogo.** (a) Bootstrap em dois estágios, sorteando corpora e depois documentos; (b) meta-análise de efeitos aleatórios das médias por corpus (DerSimonian-Laird, intervalo de Hartung-Knapp com k − 1 graus de liberdade, 4 com cinco corpora e 2 com três), com τ e I² relatados. No piloto, 3 das 8 células confirmatórias medidas de `fact_rr` tiveram |z| > 2,5 entre c2 e c3 (seção 9.3), o que sugere variância entre catálogos que o bootstrap por documento não vê. A meta-análise não decide leitura nenhuma; a estabilidade do sinal é contada catálogo a catálogo (seção 7).

## 7. Limiares de decisão

Menor efeito de interesse: δ = 0,05 em `fact_rr`, `contained_rr` e `fact_set_rr` (aproximadamente uma pergunta em dez passando da posição 2 para a 1). Cada célula confirmatória recebe, em cada família, uma de quatro leituras:

- **B acima** (ou **B abaixo**): p ajustado por Holm abaixo de 0,05 na família, com o sinal do ponto.
- **Equivalente**: os dois testes unilaterais contra +δ e −δ (TOST, intervalo bootstrap de 90%) rejeitam, com Holm sobre os p de TOST das células bilaterais da família (as 6 B − F em `fact_rr`, as 12 em `contained_rr` e em `fact_set_rr`; seção 6).
- **Inconclusiva**: nenhuma das anteriores.

**As 6 células B − C da família `fact_rr` têm leituras próprias (seção 5).** Uma de duas, pelo teste de não inferioridade: **B não inferior** (p unilateral ajustado por Holm na família abaixo de 0,05) ou **inferioridade não descartada** (o resto). Separadamente, e só como descrição, sem teste nem ajuste: **B abaixo** quando o intervalo percentil de 95% fica inteiro abaixo de zero. "B acima" e "equivalente" não se aplicam a essas células; "inferioridade não descartada" não é indício de que B seja pior por mais de δ.

**Células sem poder.** δ não é afrouxado. O relatório lista, por família, as células em que a leitura não era alcançável. Nas células bilaterais é a equivalência: aquelas em que (z₀,₉₅ + z₀,₉) · SE = 2,93 · SE, com o SE do bootstrap confirmatório, passa de δ, isto é, em que mesmo um efeito verdadeiro nulo teria menos de 80% de chance de sair "equivalente" sem ajuste; ao lado, a mesma lista no pior caso do Holm de TOST, (z₁₋₀,₀₅/ₘ + z₀,₉) · SE com m as células bilaterais da família: (z₁₋₀,₀₅/₆ + z₀,₉) · SE = (2,394 + 1,282) · SE = 3,68 · SE nas 6 B − F de `fact_rr`, e (z₁₋₀,₀₅/₁₂ + z₀,₉) · SE = 3,92 · SE em `contained_rr` e `fact_set_rr`. Nas células de não inferioridade é (z₀,₉₅ + z₀,₈) · SE = 2,49 · SE, e no pior caso de Holm (z₁₋₀,₀₅/₁₂ + z₀,₈) · SE = 3,48 · SE: acima de δ, mesmo uma diferença verdadeira nula teria menos de 80% de chance de sair "B não inferior". Uma célula "inconclusiva" ou "inferioridade não descartada" dessa lista é lida como "sem poder", não como indício de diferença. A estimativa prévia com a variância do piloto está na seção 9.2.

**Sinal estável.** Um sinal é **estável** quando a célula é "B acima" ou "B abaixo" e a diferença por corpus tem o mesmo sinal em pelo menos ⌈0,8 · k⌉ dos k catálogos confirmatórios que têm a métrica: 4 de 5, ou 3 de 3 se forem três. Quando algum catálogo não tem pergunta para a métrica (um corpus sem multi-hop, em `fact_set_rr`, seção 3), k é o número dos que têm, a contagem é ⌈0,8 · k⌉ sobre eles, e o relatório traz um aviso. Uma célula significativa por Holm que não cumpre a contagem é **dependente do catálogo**, e o texto não generaliza o sinal dela para além dos corpora medidos. A meta-análise (seção 6) é relatada ao lado, com τ e I², como sensibilidade, e não muda essas leituras. Um sinal contrário ao do piloto é relatado como tal, sem nova regra. Nas 6 células de não inferioridade (B − C em `fact_rr`, que nunca é positivo, e onde "B abaixo" é descritivo) a regra é a análoga (Q22, 2026-11-28): a não inferioridade é **estável** quando a célula é "B não inferior" e a média de B − C por corpus fica acima de −δ em pelo menos ⌈0,8 · k⌉ dos k catálogos com a métrica (4 de 5, ou 3 de 3); uma célula "B não inferior" que não cumpre a contagem é **dependente do catálogo**.

`fact_hit`, `set_rr` e as células de S1 não recebem nenhuma dessas leituras.

## 8. Varreduras e ablações

### 8.1 Limiar de fronteira (granularidade)

**Grade.** O limiar não é comparável entre checkpoints (nos reajustados da decisão 0018, S1 corta em 0,7993, S2 em 0,4616 e S0 em 0,5658; na fase 1, S1 cortava em 0,0673), então a grade é de taxa de corte: r ∈ {0,25; 0,5; 0,75; 1; 1,5; 2; 3; 4} vezes a taxa de fronteiras do oracle no corpus de desenvolvimento (60 de 509 janelas, 11,8%). Para cada checkpoint e cada r, o limiar t(r) é o quantil das probabilidades calibradas nas janelas de `runs/dev` que faz o satélite cortar em r · 11,8% delas. Os 24 limiares são calculados só sobre `runs/dev`, por `scripts/threshold_grid.py`, gravados num arquivo versionado (`docs/fase-2/grade-limiar.json`) e commitados antes de gerar o primeiro corpus confirmatório. Um ponto que o checkpoint não atinge (empates de probabilidade, provável em S1) é retirado nesse arquivo, antes da rodada, com o motivo. O limiar do próprio checkpoint entra como nono ponto, que é a célula confirmatória da seção 5.

**Execução.** Em cada ponto, B roda com `--threshold t(r)`, e C e F leem o `budget_B.json` daquele B (o orçamento é recalculado para cada B). Na varredura só roda `truncate`; as outras regras de orçamento ficam nas células da seção 8.2. S0, S1 e S2, seletor lexical e do satélite, nos corpora confirmatórios; cada execução num corpus copiado, como hoje, planejada e dividida por `scripts/sweep_2a.py`. A curva é Δ(r) = B − C (e B − F) em `fact_rr` sobre as perguntas factuais, contra log₂ r.

**Banda e multiplicidade ao longo da grade.** Para cada curva, a mesma reamostra de documentos (estratificada por corpus) recalcula todos os pontos; com ŝ_k o desvio bootstrap do ponto k, M_b = max_k |Δ*_kb − Δ̂_k| / ŝ_k, e c é o quantil de 95% de M_b. O quantil é unilateral em M, que já toma os dois sinais pelo valor absoluto: o índice n − ⌈0,05 n⌉ dos M_b ordenados (o menor valor com menos de 5% das reamostras acima dele; 9 500 com 10 000 reamostras, 47 500 com 50 000). A banda simultânea Δ̂_k ± c · ŝ_k controla o erro sobre a grade inteira, de modo que olhar oito pontos não dá oito chances de achar um sinal. A banda, o p e o cruzamento confirmatórios são calculados por `scripts/confirm_2a.py`, com `curve_band` de `ai_librarian/analysis/stats2a.py`; `scripts/robustness_2a.py` é exploratório (intervalos ponto a ponto e o cruzamento por uma regra anterior a Q20, um corpus por série) e não entra na leitura confirmatória.

**Cruzamento.** Uma curva **cruza zero** quando a banda simultânea fica inteira acima de zero em algum ponto e inteira abaixo em outro. É um teste de interseção-união: o p da curva é o maior dos dois p unilaterais (o nível da banda que primeiro exclui zero de cada lado), e não se corrige pelos dois lados. A decisão é a do p: a curva cruza zero quando os dois p unilaterais ficam abaixo de 0,05; com o índice acima isso coincide com a banda, e um p exatamente igual a 0,05 não é cruzamento. A **posição** do cruzamento é a interpolação linear em log₂ r entre o último ponto de um sinal e o primeiro do outro, nas estimativas pontuais; o **intervalo** é o percentil 2,5–97,5 da mesma posição recalculada em cada reamostra, pareada pela regra abaixo. Quando a reamostra não tem o cruzamento pareado, ela conta como cruzamento fora da grade, e quando isso põe o percentil fora da grade o intervalo fica aberto daquele lado ("abaixo de r = 0,25" ou "acima de r = 4").

**Vários cruzamentos (Q20).** A regra é a que `curve_band` implementa em `ai_librarian/analysis/stats2a.py`:

- **O que é um cruzamento.** Uma troca estrita de sinal entre dois pontos vizinhos da grade, Δ_k · Δ_{k+1} < 0, nas estimativas pontuais e, pela mesma regra, em cada reamostra. Um ponto exatamente zero não é de nenhum lado: +, 0, − não conta como cruzamento. Cada cruzamento tem uma **direção** (de positivo para negativo, ou de negativo para positivo) e uma posição interpolada linearmente em log₂ r entre os dois pontos.
- **Pareamento por direção e ordem.** Dentro de cada direção, os cruzamentos são numerados da esquerda para a direita (de r pequeno para r grande), separadamente nas estimativas pontuais e em cada reamostra. O k-ésimo cruzamento de + para − das estimativas pontuais é pareado, em cada reamostra, com o k-ésimo cruzamento de + para − dela, e o mesmo para − para +. Não há pareamento por proximidade: um cruzamento de direção oposta nunca entra no intervalo de outro, ainda que esteja mais perto, e cruzamentos a mais na reamostra, além dos que as estimativas pontuais têm naquela direção, não entram em intervalo nenhum.
- **Reamostra sem o par.** Se a reamostra tem menos de k cruzamentos naquela direção, a posição dela é −∞ ou +∞, decidida só pelo primeiro ponto da reamostra (r = 0,25): para um cruzamento de + para −, −∞ quando ela começa em zero ou abaixo e +∞ quando começa acima; para um de − para +, −∞ quando começa em zero ou acima e +∞ quando começa abaixo.
- **Intervalo.** Percentis 2,5 e 97,5 das posições pareadas, com os ±∞ dentro da ordenação, na convenção de `analysis._percentiles` (índice int(α (n − 1)) dos valores ordenados). Um percentil que cai em −∞ deixa o intervalo aberto abaixo, em +∞ aberto acima.
- **O que se relata.** Todo cruzamento das estimativas pontuais, haja ou não cruzamento pelo critério da banda, com a direção, a posição, o intervalo (ou o lado aberto), a fração de reamostras em que o par existe e as frações postas abaixo e acima da grade; e, para a curva inteira, a fração de reamostras sem nenhuma troca de sinal, em qualquer direção.
- **Reamostras indefinidas.** Uma reamostra em que algum ponto da curva fica sem pergunta sorteada sai da banda, do p e dos intervalos.

A existência de cruzamento, que é o teste confirmatório, continua sendo a da banda: uma curva que cruza zero pela banda e não tem estimativa pontual exatamente zero tem pelo menos um cruzamento nas estimativas pontuais (com um ponto zero no meio, como +, 0, −, pode não ter nenhum), e uma com cruzamentos nas estimativas pontuais pode não cruzar pela banda.

**O que é confirmatório na varredura.** A existência de cruzamento em oito curvas: {B − C, B − F} × {S0, S2} × {seletor lexical, seletor do satélite}, com Holm sobre os oito p de curva. As curvas de S1 são descritivas (seção 5), e todas as curvas de `contained_rr`, `fact_set_rr`, `fact_hit` e de `fact_rr` com todas as perguntas são exploratórias. A posição e o intervalo do cruzamento são estimativas, não testes.

### 8.2 Orçamento exato

Nas 12 células confirmatórias (e nas de S1, descritivas), as três regras de orçamento (`truncate`, a regra de 2026-11-27 de chunks inteiros e `fill`) rodam lado a lado, nos corpora confirmatórios e no catálogo de 200 (seção 8.4). A confirmatória é `truncate`; as outras duas são ablação, com intervalo e sem teste, e `fill` vem marcada porque altera a ordem do ranking (seção 4). O relatório traz, por célula, a razão de tokens C/B e F/B nas três regras.

### 8.3 Seletor × `top_k`

Exploratório. Seletores: lexical, do satélite e cross-encoder. O cross-encoder está implementado como seletor de B e F em `ai_librarian/librarian/selector.py` (`--selector ce:…` em `ai_librarian/cli.py`); F roda sob o seletor de B. `top_k` de B ∈ {1, 2, 3, 5, 8}, com C e F no orçamento de cada B. Segmentadores: oracle e S0. Intervalo bootstrap por documento estratificado, sem ajuste de multiplicidade, sem regra de decisão.

O cross-encoder lê no máximo 512 tokens por par pergunta-unidade, e o relatório grava quantas unidades foram cortadas (`selector_truncated`). No template isso pesa pouco; na 2b é um problema, porque as páginas do corpus escrito por LLM têm cerca de 800 tokens e F, com a página como unidade, seria julgado pelo começo dela. Fica anotado para a 2b, sem solução na 2a.

### 8.4 Ablação: catálogo único de 200

Exploratória. O catálogo de 200 documentos (semente 20261206, seção 3) roda as 12 células confirmatórias (e as de S1, descritivas) nas três regras de orçamento, sem varredura de limiar nem de seletor × `top_k`. Bootstrap por documento dentro do catálogo, intervalo de 95%, sem teste. A pergunta é se B − C e B − F mudam quando o catálogo tem cinco vezes mais distratores; a comparação com a estimativa conjunta dos cinco catálogos de 40 é descritiva. O regime de 40 é o que os autores consideram mais próximo do uso real (seção 3), e o de 200 não substitui a leitura confirmatória.

### 8.5 Limitação do template: documentos do mesmo tamanho

Todo documento do template tem 4 páginas. O uso real mistura livros, papers e notas de aula de tamanhos muito diferentes, e com isso a fração do orçamento que cada documento ocupa, a densidade de distratores por documento e o número de unidades por documento. A 2a não cobre essa heterogeneidade: nenhum resultado dela vale para catálogos de tamanhos mistos sem outra medida.

## 9. Poder

### 9.1 Método

`scripts/power_2a.py` (sem argumentos) lê os relatórios por pergunta de c2 e c3 (80 documentos independentes; c1 fica fora porque tem os documentos de c2): os do oracle (seletor lexical e do satélite) e de S0 em `experiment/results/2026-11-27-corpus-regra-multi-hop` (c2) e `2026-11-27-corpus-segunda-semente` (c3), e os de S1 e S2 em `experiment/results/2026-11-28-piloto-checkpoints-reajustados/c2` e `/c3`, com os checkpoints reajustados da decisão 0018 (`--refit` com os diretórios de 2026-11-27 reproduz os números dos checkpoints de 2026-11-20). Ele soma as diferenças pareadas por documento e estimam o erro-padrão da média como o bootstrap por documento o vê. A média é uma razão (soma das diferenças sobre número de perguntas dos documentos sorteados), então a variância é a linearizada:

SE² = J/(J−1) · Σ_j (T_j − θ n_j)² / (Σ_j n_j)²

com T_j a soma das diferenças do documento j, n_j o número de perguntas dele e J o número de documentos com perguntas naquela métrica. Com N documentos, SE_N = SE · √(J / (p N)), onde p é a fração de documentos que têm a métrica (1 para `fact_rr` e `contained_rr`; 0,237 para `fact_set_rr`, porque só 19 dos 80 documentos têm pergunta multi-hop, em média 2,8 cada). O script lê as perguntas por `kind`: factuais em `fact_rr` e `contained_rr`, multi-hop em `fact_set_rr` (e todas em `fact_rr` de sensibilidade). As células são as 12 da seção 5; as 4 de S0 e S2 com o seletor do satélite não têm piloto e saem como "no pilot". S1 sai como linha descritiva, fora dos resumos. A saída começa pela conferência do teto de C (seção 2) e depois traz quatro tabelas, às quais as seções 9.2 e 9.3 se referem pela ordem: o menor efeito detectável por célula, o critério de poder por célula, o resumo por família e o menor efeito detectável com a variância entre catálogos.

- **Células bilaterais** (todas, exceto B − C em `fact_rr`): o menor efeito detectável com 80% de poder e α 0,05 bilateral é (z₀,₉₇₅ + z₀,₈) · SE_N = (1,960 + 0,842) · SE_N = 2,80 · SE_N; entre colchetes, o mesmo com α 0,05/12 (Bonferroni sobre a família de 12 células, o pior caso de Holm), (z₁₋₀,₀₂₅/₁₂ + z₀,₈) = 2,865 + 0,842 = 3,71.
- **Células de não inferioridade** (B − C em `fact_rr`, seção 5): o fator é unilateral, (z₀,₉₅ + z₀,₈) · SE_N = (1,645 + 0,842) · SE_N = 2,49 · SE_N, e no pior caso de Holm (z₁₋₀,₀₅/₁₂ + z₀,₈) = 2,638 + 0,842 = 3,48. Aqui o número é a distância acima de −δ que a diferença verdadeira precisa ter para o teste declarar "B não inferior" com 80% de poder; ele é também o critério de poder da célula (seção 7), que vale com a diferença verdadeira nula.

**Conferência.** 1,96 · SE linearizado contra a meia-largura gravada do bootstrap por documento, onde a gravada lê as mesmas perguntas: em `fact_rr` sobre todas as perguntas, as duas batem até 0,003 nas células-corpus (por exemplo 0,061 contra 0,060 em B − C sob o oracle no c2); em `fact_set_rr` a linearizada é de 0 a 0,009 maior, então os números de `fact_set_rr` abaixo são um pouco conservadores. Para `fact_rr` e `contained_rr` só nas factuais não há bootstrap gravado para conferir; a fórmula é a mesma.

### 9.2 Menor efeito detectável, por número de documentos

`fact_rr` sobre as perguntas factuais, nas 12 células confirmatórias, com a variância por documento e sem variância entre catálogos (primeira tabela de `scripts/power_2a.py`). "NI" é não inferioridade: o número é a distância acima de −δ que a diferença verdadeira precisa ter (seção 9.1). Entre colchetes, o pior caso de Holm.

| célula (seletor) | B − | teste | diferença no piloto | N = 40 | N = 80 | N = 120 | N = 200 |
|---|---|---|---|---|---|---|---|
| oracle (lexical) | C | NI | −0,260 | 0,054 [0,076] | 0,038 [0,053] | 0,031 [0,044] | 0,024 [0,034] |
| oracle (lexical) | F | bilateral | +0,210 | 0,080 [0,105] | 0,056 [0,074] | 0,046 [0,061] | 0,036 [0,047] |
| S0 (lexical) | C | NI | −0,132 | 0,050 [0,070] | 0,035 [0,050] | 0,029 [0,041] | 0,022 [0,031] |
| S0 (lexical) | F | bilateral | +0,380 | 0,086 [0,114] | 0,061 [0,081] | 0,050 [0,066] | 0,038 [0,051] |
| S2 (lexical) | C | NI | −0,100 | 0,033 [0,046] | 0,023 [0,033] | 0,019 [0,027] | 0,015 [0,021] |
| S2 (lexical) | F | bilateral | +0,406 | 0,078 [0,103] | 0,055 [0,073] | 0,045 [0,059] | 0,035 [0,046] |
| oracle (satélite) | C | NI | −0,004 | 0,009 [0,012] | 0,006 [0,008] | 0,005 [0,007] | 0,004 [0,005] |
| oracle (satélite) | F | bilateral | +0,054 | 0,035 [0,047] | 0,025 [0,033] | 0,020 [0,027] | 0,016 [0,021] |
| S0 (satélite) | C, F | NI, bilateral | sem piloto | – | – | – | – |
| S2 (satélite) | C, F | NI, bilateral | sem piloto | – | – | – | – |

De onde vem cada linha: oracle e S0 dos relatórios de 2026-11-27 (`experiment/results/2026-11-27-corpus-regra-multi-hop`, c2, e `-corpus-segunda-semente`, c3); S2 dos de 2026-11-28 com o checkpoint reajustado (`experiment/results/2026-11-28-piloto-checkpoints-reajustados/c2` e `/c3`, decisão 0018). Com o checkpoint S2 de 2026-11-20, os números de S2 nas três famílias mudam no máximo 0,006.

Resumo, mediana (mínimo a máximo) das células medidas:

| métrica (perguntas) | teste, células | N = 40 | N = 80 | N = 120 | N = 200 | N = 120, Holm no pior caso | N = 200, Holm no pior caso |
|---|---|---|---|---|---|---|---|
| `fact_rr` (factuais), B − F | bilateral, 4 | 0,079 (0,035 a 0,086) | 0,056 (0,025 a 0,061) | 0,045 (0,020 a 0,050) | 0,035 (0,016 a 0,038) | 0,060, máximo 0,066 | 0,047, máximo 0,051 |
| `fact_rr` (factuais), B − C | NI, 4 | 0,042 (0,009 a 0,054) | 0,029 (0,006 a 0,038) | 0,024 (0,005 a 0,031) | 0,019 (0,004 a 0,024) | 0,034, máximo 0,044 | 0,026, máximo 0,034 |
| `contained_rr` (factuais) | bilateral, 8 | 0,093 (0,066 a 0,125) | 0,066 (0,046 a 0,088) | 0,054 (0,038 a 0,072) | 0,042 (0,029 a 0,056) | 0,071, máximo 0,095 | 0,055, máximo 0,074 |
| `fact_set_rr` (multi-hop) | bilateral, 8 | 0,089 (0,039 a 0,110) | 0,063 (0,028 a 0,078) | 0,051 (0,022 a 0,064) | 0,040 (0,017 a 0,049) | 0,068, máximo 0,084 | 0,053, máximo 0,065 |
| `fact_rr` (todas, sensibilidade) | bilateral, 8 | 0,067 (0,037 a 0,099) | 0,047 (0,026 a 0,070) | 0,039 (0,021 a 0,057) | 0,030 (0,016 a 0,044) | 0,051, máximo 0,075 | 0,039, máximo 0,058 |

(terceira tabela do script.) Na versão anterior desta seção, com o S2 de 2026-11-20 e fator bilateral nas oito células de `fact_rr`, a mediana delas era 0,026 com 200 documentos (0,035 com Holm, máximo 0,051); separar as de não inferioridade não muda o máximo, que é de B − F sob S0, e baixa a parte de B − C. Em `contained_rr` o máximo com 200 documentos passou de 0,055 a 0,056 (0,073 a 0,074 com Holm), por S2; `fact_set_rr` não mudou. Em `fact_set_rr`, 40, 80, 120 e 200 documentos correspondem a cerca de 10, 19, 28 e 47 documentos com pergunta multi-hop. A meia-largura de 0,036 que o roadmap cita é de `contained_rr` com o bootstrap por pergunta, anterior à decisão 0016.

**Poder para a leitura de cada célula** (segunda tabela do script; critério da seção 7: 2,93 · SE_N para equivalência nas células bilaterais, e no pior caso do Holm de TOST 3,68 · SE_N nas 6 B − F de `fact_rr` e 3,92 · SE_N nas outras famílias; 2,49 · SE_N e 3,48 · SE_N para não inferioridade em B − C de `fact_rr`; sem poder quando passa de δ = 0,05):

- `fact_rr`. As quatro células de não inferioridade medidas têm poder com 120 e com 200 documentos, também no pior caso de Holm (no máximo 0,044 e 0,034). Nas quatro B − F (equivalência), com 200 documentos todas têm poder sem ajuste, e no pior caso de Holm falta em B − F sob S0 com o seletor lexical (0,0505; B − F sob o oracle lexical fica em 0,047 e sob S2 em 0,046); com 120, falta sem ajuste em B − F sob S0 lexical (0,052) e, no pior caso de Holm, nas três B − F com o seletor lexical (0,059 a 0,065). Com o fator de 3,92 da versão anterior (Holm de TOST sobre as 12 células) esses números eram 0,054, 0,0498 e 0,049, e 0,063 a 0,070; a mudança não tira nem dá poder a nenhuma célula.
- `contained_rr`. Com 200 documentos, falta sem ajuste em 3 das 8 (B − C sob o oracle lexical, S0 e S2: 0,052, 0,054 e 0,058) e no pior caso de Holm em 7 das 8 (0,050 a 0,078; só B − F sob o oracle lexical, 0,041, tem poder). A versão anterior dizia seis das oito: B − F sob S0 lexical fica em 0,0501, que ela arredondou para 0,050; é correção de contagem, não efeito dos números novos. Com 120, falta sem ajuste em 6 das 8 e no pior caso de Holm em todas.
- `fact_set_rr`. Com 200 documentos, falta sem ajuste em 1 das 8 (B − C com o seletor do satélite e o oracle, 0,051) e no pior caso de Holm em 6 das 8 (0,053 a 0,069); com 120, em 6 das 8 nos dois casos.

**Mudanças de poder.** Com os números novos (S2 reajustado e o fator unilateral nas células de não inferioridade), nenhuma célula passa de "com poder" para "sem poder" em nenhum tamanho. Duas passam de "sem poder" para "com poder", só pelo fator unilateral e em tamanhos fora do plano, no pior caso de Holm: B − C sob S0 lexical com 80 documentos (0,056 em equivalência, 0,050 em não inferioridade) e B − C sob S2 lexical com 40 (0,059 e 0,046).

**O que o piloto prevê para as células de não inferioridade.** Com a diferença do piloto como verdadeira, o poder de declarar "B não inferior" é zero em B − C sob o oracle, S0 e S2 com o seletor lexical (−0,260, −0,132 e −0,100, todas abaixo de −δ) e 1,00 em B − C com o seletor do satélite e o oracle (−0,004) (última coluna da segunda tabela do script). A leitura esperada é "inferioridade não descartada", com "B abaixo", nas três primeiras, e "B não inferior" na quarta. Ter poder pelo critério da seção 7 quer dizer que uma diferença verdadeira nula seria declarada não inferior; não quer dizer que estas o serão.

As quatro células novas (S0 e S2 com o seletor do satélite) não têm variância medida; supõe-se a faixa das oito acima. As células de S1, descritivas, ficam fora destes números (o script as imprime como `s1/lexical (descr.)`; em `fact_rr` sobre as factuais elas coincidem com as do oracle lexical).

### 9.3 Variância entre catálogos

As médias de c2 e c3 diferem mais do que o erro dentro de cada um explica em três das oito células de `fact_rr` (factuais): z = −3,59 (oracle, lexical, B − C), −2,51 (oracle, lexical, B − F) e +3,13 (oracle, satélite, B − F); as outras ficam abaixo de 2 em módulo (S2 reajustado: −0,35 em B − C e −0,77 em B − F). Somando ao erro dentro dos corpora a variância entre catálogos estimada por momentos com esses dois corpora (τ de 0,068, 0,062 e 0,035 nessas células, no máximo 0,005 nas outras; quarta tabela do script), o menor efeito detectável com 200 documentos em cinco catálogos sobe para 0,080 em B − C sob o oracle lexical (não inferioridade; 0,111 no pior caso de Holm), 0,086 em B − F sob o oracle lexical e 0,047 em B − F com o seletor do satélite; com 120 documentos em três catálogos, para 0,103, 0,111 e 0,061. Com esse τ, B − C sob o oracle lexical fica sem poder para não inferioridade (0,080 > δ), o que não muda a leitura esperada dela, que o piloto põe em −0,260. Com τ = 0,062, B − F sob o oracle lexical também perde o poder para equivalência (2,93 · SE_N = 0,090 > δ com 200 documentos, contra 0,037 sem τ; 0,112 no pior caso de Holm); B − F com o seletor do satélite fica na borda sem ajuste (0,049) e sem poder no pior caso de Holm (0,062). Em `fact_set_rr`, com τ = 0,023, B − F sob S2 perde o poder para equivalência sem ajuste (0,052, contra 0,043 sem τ). As outras células têm τ de no máximo 0,016 e não mudam de classificação. Em `contained_rr` τ é zero nas oito células, e em `fact_set_rr` fica em no máximo 0,023 (B − F sob S2; era 0,018 com o S2 de 2026-11-20). Com dois corpora, τ é um número grosseiro, e é por isso que a meta-análise entre os corpora entra como sensibilidade (seção 6) e não como estimativa fixada agora. A consequência para o desenho: ganha-se mais com mais catálogos que com mais documentos por catálogo, e é por isso que a amostra cresce em catálogos de 40 e o sinal estável é contado catálogo a catálogo.

### 9.4 O corpus de treino (200 documentos, semente 101)

Os manifestos gravados nos relatórios de B dizem que S1 e S2 foram ajustados em `runs/train` (semente 101, n 200) com `documents: 64`, e o comando de 2026-11-20 passa `--max-docs 64`. No código atual, `satellite fit --signal s1|s2` lê `load_corpus_documents(train)[:max_docs]`, e `load_corpus_documents` ordena os documentos por nome de arquivo: o ajuste viu os documentos 000 a 063 (S1 com as fronteiras do oracle, S2 com os rótulos que S0 deu a eles). S0 não foi ajustado em `runs/train`; ele e os três checkpoints escolheram pergunta, temperatura e limiar em `runs/dev` (semente 202). Assim, os documentos 064 a 199 (136) nunca foram vistos por nenhum ajuste, e 000 a 063 contaminam S1 e S2.

Mesmo os 136 limpos não são a melhor escolha, por três razões: (a) num catálogo único de 200 documentos o instrumento muda (seção 3), e recortá-los em catálogos de 40 pede uma ferramenta de recorte que não verifiquei existir; (b) o corpus foi gerado sob a regra `adjacent`, então as perguntas multi-hop teriam de ser regeneradas com `unique-topics` (os documentos não mudam); (c) o commit do ajuste de 2026-11-20 (e9cea28) não foi encontrado (decisão 0018), então para os checkpoints da fase 1 a ordem "primeiros 64 por nome" está verificada pelo código atual e pelo manifesto, não pelo código que rodou; para os reajustados ela vale pelo código que rodou (7cbb56b). Corpora novos de semente nova custam o mesmo e não têm nenhuma dessas ressalvas. Decisão: `runs/train` não entra na 2a.

Uma ressalva que vale para qualquer corpus template, novo ou não: o banco de fatos é comum, e 95 das 227 páginas esperadas do c1 são idênticas byte a byte a uma página de outro documento. Páginas idênticas às que S1 e S2 viram no ajuste podem aparecer nos corpora confirmatórios; a taxa não foi medida.

### 9.5 Tamanho recomendado

**200 documentos novos, em cinco catálogos de 40 (sementes 20261201 a 20261205).** Com eles, em `fact_rr` (factuais) o menor efeito detectável das quatro células B − F medidas fica em 0,035 de mediana (0,047 com Holm no pior caso, máximo 0,051), abaixo de δ = 0,05 e das quatro diferenças B − F do piloto (a menor, +0,054, é a do seletor do satélite com o oracle, cujo MDE é 0,016 sem ajuste e 0,021 no pior caso de Holm). As quatro células B − C de não inferioridade pedem uma distância de 0,019 de mediana acima de −δ (0,026 com Holm, máximo 0,034), então todas têm poder pelo critério da seção 7; o piloto, porém, põe três delas abaixo de −δ (seção 9.2), e a leitura esperada nelas é "inferioridade não descartada". Em `contained_rr` fica em 0,042 de mediana (0,055 com Holm, máximo 0,074), perto de δ: com a variância do piloto, a família de `contained_rr` detectaria cinco das oito diferenças do piloto, e não B − C sob S0 e S2 (−0,033 e −0,039) nem B − F com o seletor do satélite (+0,015). Em `fact_set_rr` fica em 0,040 de mediana: com a variância do piloto, a família detectaria quatro das oito diferenças do piloto sem ajuste (B − C sob o oracle com os dois seletores e sob S2, B − F com o seletor do satélite) e duas no pior caso de Holm (as duas com o seletor do satélite); a família multi-hop tem poder baixo mesmo com 200 documentos, e o relatório diz isso. B − C nela é positivo nas quatro células medidas (+0,007 a +0,131). Como é ela a única que pode responder "B supera C?" no template (seção 5), essa pergunta fica, de fato, para a 2b. Com três catálogos (120 documentos), B − F em `fact_rr` fica em 0,045 de mediana (0,060 com Holm, máximo 0,066), B − C de não inferioridade em 0,024 (0,034 com Holm, máximo 0,044), `contained_rr` em 0,054 (0,071, máximo 0,095) e `fact_set_rr` em 0,051 (0,068, máximo 0,084); a variância entre catálogos do oracle lexical, se se confirmar, pesa mais (seção 9.3). Cinco catálogos também dão à regra de sinal estável alguma folga (4 de 5) e à meta-análise algum grau de liberdade.

## 10. Confirmatório e exploratório

| leitura | estatuto |
|---|---|
| 12 células de B − C e B − F em `fact_rr`, perguntas factuais, Holm (B − C como não inferioridade unilateral, δ = 0,05; B − F bilateral) | confirmatório; leitura final quando discorda de `contained_rr` |
| "B abaixo" nas 6 células B − C de `fact_rr` (IC 95% inteiro abaixo de zero) | descritivo |
| 12 células em `contained_rr`, perguntas factuais, Holm | confirmatório |
| tabela de discordâncias `fact_rr` × `contained_rr`, com a causa | pré-registrada, descritiva |
| 12 células em `fact_set_rr`, perguntas multi-hop, Holm | confirmatório, poder baixo |
| sinal estável (Holm e mesmo sinal em 4 de 5 catálogos, ou 3 de 3); não inferioridade estável (Holm e média acima de −δ em 4 de 5, ou 3 de 3) | confirmatório |
| existência de cruzamento em 8 curvas (S0 e S2, `fact_rr`), banda simultânea, Holm | confirmatório |
| posição e intervalo do cruzamento | estimativa pré-registrada |
| S1 em todas as células, ablações e curvas | descritivo, sem teste |
| curvas de toda métrica que não `fact_rr` factual | exploratório |
| `fact_rr` com todas as perguntas | sensibilidade |
| `set_rr` | exploratório |
| `fact_hit` em tudo | descritivo (adendo da 0016) |
| regras de orçamento `fill` (marcada: altera a ordem) e de chunks inteiros | ablação |
| catálogo único de 200 (semente 20261206) | ablação exploratória |
| seletor × `top_k`, cross-encoder | exploratório |
| c1, c2 e c3 | piloto e replicação, fora do teste |
| bootstrap por pergunta, dois estágios, meta-análise (τ, I²) | sensibilidade |

## 11. Ordem e desvios

1. Versionar este pré-registro e a decisão 0017.
2. Calcular com `scripts/threshold_grid.py`, só a partir de `runs/dev`, e versionar `docs/fase-2/grade-limiar.json`.
3. Escrever o bootstrap estratificado por corpus, o p bootstrap, Holm, TOST, o teste de não inferioridade de B − C em `fact_rr`, a lista de células sem poder para equivalência e para não inferioridade, a regra de sinal estável, a tabela de discordâncias, o controle de manipulação, a meta-análise, a banda simultânea e o cruzamento (`scripts/confirm_2a.py`, com `ai_librarian/analysis/stats2a.py`), com testes, e rodá-los no piloto antes de gerar os corpora confirmatórios.
4. Decidir por escrito, com o custo estimado da 2c, se são cinco ou três catálogos, e commitar.
5. Gerar os corpora confirmatórios e o catálogo de 200, conferir `bank_sha256` e rodar `multi_hop_labels.py`.
6. Rodar (`scripts/sweep_2a.py` planeja e divide a grade) e analisar.

Qualquer mudança depois do passo 1 (métrica, grade, δ, sementes, famílias, número de corpora) é registrada numa decisão nova com data e motivo, e a análise original roda também.

**Desvios registrados.**

- **2026-11-28, checkpoints ([decisão 0018](../decisions/0018-a-fase-2a-usa-os-checkpoints-reajustados.md)).** Os checkpoints de 2026-11-20 que a seção 3 fixa não foram encontrados (os do repositório de pesquisa local são de 2026-10-08, de um gerador anterior). A 2a usa S0, S1 e S2 reajustados em 2026-11-28 com os comandos de 2026-11-20, no commit 7cbb56b, sobre `runs/train` e `runs/dev` regenerados com `--multi-hop-rule adjacent`; os limiares passam a S0 0,5658 (igual), S1 0,7993 (era 0,0673) e S2 0,4616 (era 0,4697), e as seções 5 e 8.1 já os citam. A seção 3 dizia "os de 2026-11-20, sem novo ajuste" e que eles "estão no repositório de pesquisa dos autores"; esses trechos foram substituídos pelo texto atual da seção 3, que segue a 0018 (checkpoints reajustados no commit 7cbb56b; os de 2026-11-20 e o commit e9cea28 não foram encontrados). As células de S1 e S2 do piloto (c2, c3) rodam de novo com os checkpoints reajustados, e a direção esperada de S2 (seção 5) e a variância e o poder da seção 9 são recalculados quando voltarem. Voltaram em 2026-11-28 (`experiment/results/2026-11-28-piloto-checkpoints-reajustados/`: S1 idêntico ao gravado, só S2 mudou), e as seções 5 e 9 já usam os números de S2 reajustado. S0 e o oracle não mudam. A grade de limiar (passo 2) é calculada sobre os checkpoints reajustados. Como este desvio vem antes do passo 1, não há análise original com os checkpoints antigos para rodar ao lado.
- **2026-11-28, regra de vários cruzamentos (Q20).** A seção 8.1 passou a descrever a regra que `curve_band` (`ai_librarian/analysis/stats2a.py`) implementa: pareamento por direção e ordem, e posição fora da grade decidida pelo primeiro ponto da reamostra. É uma precisão do texto, antes do passo 1, e não muda o teste de existência de cruzamento.
- **2026-11-28, não inferioridade de B − C em `fact_rr` (Q21, [decisão 0017](../decisions/0017-a-fase-2a-le-o-fato-e-pre-registra-o-protocolo.md)).** Nas perguntas factuais do template, C tem `fact_rr` = 1,000 em todas as execuções do piloto (a pergunta traz o fato quase literalmente e a busca híbrida de C sempre o põe em primeiro), então B − C nunca é positivo ali. As 6 células B − C da família `fact_rr` passam a teste de não inferioridade unilateral (H0: B − C ≤ −δ, δ = 0,05, p bootstrap unilateral), com Holm na família junto com as 6 células B − F, que continuam bilaterais; leituras "B não inferior" ou "inferioridade não descartada" e, descritiva, "B abaixo" (seções 5, 6 e 7). Em `contained_rr` C não está no teto (24 das 227 e 24 das 233 perguntas factuais com valor 1), e a regra não se aplica a essa família. O poder da seção 9 foi recalculado com o fator unilateral nessas células. Vem antes do passo 1.

- **2026-11-28, revisão da estatística confirmatória.** Correções antes do passo 1, sem dado confirmatório visto: (i) a banda simultânea usa o quantil de 95% de M (o código usava o de 97,5%, e a seção 8.1 já dizia 95%); (ii) o Holm de TOST na família `fact_rr` é sobre as 6 células B − F, porque a equivalência não se aplica às 6 de não inferioridade, e o fator do pior caso passa de 3,92 a 3,68 nessas células (seções 6, 7 e 9.2; nenhuma muda de classificação); (iii) a tabela de discordâncias conta, por braço e pergunta, as causas (a) `fact_rr` > `contained_rr` e (b) `contained_rr` > `fact_rr`, com o mapa de leituras compatíveis fixado na seção 2; (iv) o controle de manipulação da seção 4 passa a ser conferido e uma célula reprovada sai da família como falha de instrumento; (v) o sinal estável conta ⌈0,8 · k⌉ sobre os k catálogos que têm a métrica; (vi) as 8 curvas confirmatórias usam 50 000 reamostras, como o código já fazia; (vii) `scripts/robustness_2a.py` é exploratório, e a banda e o cruzamento confirmatórios são os de `scripts/confirm_2a.py`.

## 12. O que este rascunho não verificou

- Que `--selector laya` roda sobre unidades de S0, S1 e S2 (as quatro células confirmatórias novas e as duas de S1); o adendo da 0016 diz só que não foi medido.
- `--threshold`, `--top-k` e `--exact-budget` estão commitadas em 7cbb56b (`ai_librarian/cli.py`, `ai_librarian/experiment/budget.py`), com testes; não as rodei sobre um corpus.
- O seletor cross-encoder (`ai_librarian/librarian/selector.py`, `--selector ce:…`) estava sendo escrito em paralelo a esta revisão, sem commit; não o rodei, e o limite de 512 tokens foi lido no desenho, não medido.
- `scripts/threshold_grid.py` estava sendo escrito em paralelo; este texto descreve o que ele tem de fazer, não o que faz.
- `scripts/power_2a.py` foi reescrito em 2026-11-28 (12 células, filtro por `kind`, fator unilateral nas células de não inferioridade, piloto de S1 e S2 reajustados) e ainda não está commitado nem tem teste; os números da seção 9 são a saída dele sem argumentos.
- Que os limiares da grade sejam atingíveis em S1.
- O código do ajuste de 2026-11-20 (commit e9cea28), que não foi encontrado (decisão 0018); para os checkpoints da fase 1, a contaminação de `runs/train` foi lida no código atual e nos manifestos.
- O custo das rodadas (16 células com S1 × 3 regras de orçamento, nos corpora confirmatórios e no catálogo de 200; a grade de 9 pontos × 3 checkpoints × 2 seletores × 3 braços só com `truncate`, nos corpora confirmatórios), que é da fase 2c.
- A taxa de páginas idênticas entre os documentos 000–063 de `runs/train` e os corpora de avaliação.
