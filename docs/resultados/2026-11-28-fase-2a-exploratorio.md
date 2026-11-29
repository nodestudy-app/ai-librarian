# Fase 2a: leitura das células exploratórias da rodada confirmatória

Data: 2026-11-28. Tudo aqui é exploratório: intervalos de 95% por bootstrap de documentos, sem teste, sem correção por comparações múltiplas. Fonte: `experiment/results/2026-11-28-2a-confirmatorio/` (`confirm_2a.md` e `.json`, `confirm_2a_catalogue200.md`), lidas como estão. O resultado confirmatório está em [2026-11-28-fase-2a.md](2026-11-28-fase-2a.md).

Siglas: B (segmentação por tópico com o satélite, cada tópico um micro-documento), C (chunks fixos no orçamento de B), F (a página como unidade, mesmo seletor e orçamento de B). Segmentadores: oracle (as fronteiras do esqueleto do gerador), S0 (satélite sem ajuste), S1 (treinado em sintético, descritivo), S2 (auto-destilação de S0). Seletores: lexical, satélite (laya, GPU) e `ce` (cross-encoder aberto mmarco-mMiniLMv2, CPU). Δ é a diferença de média por pergunta; entre colchetes, IC 95%. `fact_rr`: perguntas factuais (1.176 em 5 catálogos de 40, 233 a 243 por catálogo; 1.177 no de 200). `fact_set_rr`: multi-hop (95 perguntas nos de 40, 92 no de 200).

## Células presentes e ausentes

- Seletor × `top_k`: 10 células de 40 documentos para `ce` (oracle e S0 × `top_k` 1, 2, 3, 5, 8) e 8 para cada um de lexical e satélite (k = 1, 2, 3, 8). O k = 5 de lexical e satélite é a própria célula padrão da grade (`DEFAULT_TOP_K` = 5; o plano não a repete), então entra pelas tabelas confirmatórias (regra `truncate`). Nada falta.
- O catálogo de 200 só tem as células de granularidade (oracle, S0, S1, S2; lexical e satélite). Não há `ce` nem `top_k` ≠ 5 nele.
- Regras de orçamento (`standard`, `truncate`, `fill`) existem só nas células de granularidade (40 e 200); as de `top_k` e `ce` usam só `truncate`.
- Ressalva do catálogo de 200: é uma semente, então o IC mede só variação entre documentos de um catálogo. Os de 40 têm cinco catálogos e heterogeneidade entre eles (I² alto em várias células).
- Ressalva dos `ce` e `top_k`: cinco catálogos de 40, IC de documentos estratificado por catálogo; o sinal por catálogo foi lido do JSON e está citado onde importa.

## 1. Seletor × `top_k` (regra `truncate`, 40 documentos)

`fact_rr`, factuais. Colunas: top_k 1 / 2 / 3 / 5 / 8. C está no teto (`fact_rr` = 1) nas factuais do template quando o orçamento é folgado, então B − C ali só pode ser ≤ 0.

B − C:

| segmentação × seletor | k1 | k2 | k3 | k5 | k8 |
|---|---|---|---|---|---|
| oracle × lexical | −0,442 [−0,465; −0,419] | −0,304 [−0,321; −0,287] | −0,264 [−0,278; −0,250] | −0,255 [−0,268; −0,242] | −0,253 [−0,266; −0,240] |
| oracle × satélite | 0,000 | 0,000 | 0,000 | 0,000 | 0,000 |
| oracle × `ce` | 0,000 | 0,000 | 0,000 | 0,000 | 0,000 |
| S0 × lexical | +0,583 [+0,550; +0,616] | −0,071 [−0,087; −0,056] | −0,085 [−0,099; −0,071] | −0,079 [−0,093; −0,066] | −0,077 [−0,091; −0,064] |
| S0 × satélite | +0,644 [+0,608; +0,678] | −0,014 [−0,021; −0,008] | −0,021 [−0,028; −0,014] | −0,020 [−0,026; −0,014] | −0,020 [−0,026; −0,014] |
| S0 × `ce` | +0,133 [+0,114; +0,152] | 0,000 | 0,000 | 0,000 | 0,000 |

(Os "0,000" têm IC [0,000; 0,000].)

B − F:

| segmentação × seletor | k1 | k2 | k3 | k5 | k8 |
|---|---|---|---|---|---|
| oracle × lexical | +0,170 [+0,150; +0,191] | +0,179 [+0,162; +0,196] | +0,174 [+0,158; +0,191] | +0,161 [+0,145; +0,177] | +0,163 [+0,147; +0,178] |
| oracle × satélite | +0,021 [+0,015; +0,028] | +0,019 [+0,014; +0,025] | +0,019 [+0,014; +0,025] | +0,019 [+0,014; +0,025] | +0,019 [+0,014; +0,025] |
| oracle × `ce` | +0,009 [+0,005; +0,012] | +0,009 | +0,009 | +0,009 | +0,009 |
| S0 × lexical | +0,802 [+0,776; +0,828] | +0,554 [+0,531; +0,576] | +0,477 [+0,455; +0,498] | +0,408 [+0,388; +0,428] | +0,355 [+0,337; +0,372] |
| S0 × satélite | +0,664 [+0,629; +0,698] | +0,148 [+0,130; +0,168] | +0,035 [+0,023; +0,047] | −0,000 [−0,009; +0,009] | −0,000 [−0,009; +0,009] |
| S0 × `ce` | +0,202 [+0,182; +0,223] | +0,024 [+0,017; +0,031] | +0,009 [+0,005; +0,012] | +0,009 | +0,009 |

`fact_set_rr`, multi-hop (95 perguntas):

| B − C | k1 | k2 | k3 | k5 | k8 |
|---|---|---|---|---|---|
| oracle × lexical | −0,003 [−0,009; 0,000] | +0,014 [−0,012; +0,045] | +0,032 [+0,003; +0,065] | +0,034 [+0,004; +0,068] | +0,034 [+0,003; +0,067] |
| oracle × satélite | −0,008 [−0,021; 0,000] | +0,061 [+0,021; +0,104] | +0,081 [+0,034; +0,132] | +0,124 [+0,081; +0,169] | +0,142 [+0,103; +0,182] |
| oracle × `ce` | −0,008 [−0,021; 0,000] | −0,002 [−0,021; +0,019] | −0,006 [−0,027; +0,018] | +0,002 [−0,024; +0,029] | +0,009 [−0,019; +0,038] |
| S0 × lexical | 0,000 | +0,011 [0,000; +0,026] | +0,016 [−0,003; +0,036] | +0,024 [+0,001; +0,048] | +0,025 [−0,001; +0,052] |
| S0 × satélite | +0,016 [0,000; +0,041] | +0,042 [+0,011; +0,083] | +0,064 [+0,029; +0,104] | +0,071 [+0,035; +0,111] | +0,078 [+0,040; +0,118] |
| S0 × `ce` | +0,053 [+0,012; +0,098] | +0,087 [+0,040; +0,138] | +0,092 [+0,044; +0,142] | +0,100 [+0,053; +0,150] | +0,112 [+0,067; +0,160] |

| B − F | k1 | k2 | k3 | k5 | k8 |
|---|---|---|---|---|---|
| oracle × lexical | 0,000 | −0,005 [−0,031; +0,021] | +0,006 [−0,020; +0,034] | 0,000 [−0,028; +0,028] | +0,003 [−0,023; +0,029] |
| oracle × satélite | −0,029 [−0,052; −0,010] | +0,024 [−0,020; +0,069] | +0,032 [−0,018; +0,084] | +0,070 [+0,027; +0,117] | +0,093 [+0,051; +0,138] |
| oracle × `ce` | 0,000 | −0,013 [−0,030; 0,000] | −0,021 [−0,037; −0,007] | −0,028 [−0,044; −0,013] | −0,021 [−0,034; −0,008] |
| S0 × lexical | 0,000 | −0,005 [−0,023; +0,012] | −0,005 [−0,025; +0,014] | −0,001 [−0,024; +0,022] | −0,002 [−0,022; +0,019] |
| S0 × satélite | +0,011 [−0,019; +0,045] | +0,025 [−0,016; +0,072] | +0,032 [−0,014; +0,082] | +0,031 [−0,019; +0,085] | +0,026 [−0,021; +0,076] |
| S0 × `ce` | +0,053 [+0,012; +0,098] | +0,079 [+0,029; +0,132] | +0,092 [+0,036; +0,150] | +0,088 [+0,031; +0,147] | +0,087 [+0,035; +0,143] |

O que os números mostram:

- **`top_k` e factuais.** Com k ≥ 2 e seletor satélite ou `ce`, B − C é 0 sob o oracle e entre 0 e −0,02 sob S0. Com lexical, B − C é negativo e encolhe com k (oracle −0,44 em k = 1, −0,25 a partir de k = 3; S0 −0,07 a −0,09). Em k = 1 sob S0, B − C é positivo (+0,13 com `ce`, +0,58 e +0,64 com lexical e satélite): o orçamento de C com um único trecho é pequeno e C deixa de estar no teto. É um regime de orçamento mínimo, e não está claro que seja o de uso.
- **B − F e `top_k`.** O efeito de B sobre F nas factuais cai com k para todos os seletores, e cai mais rápido com seletores melhores: S0 × satélite vai de +0,66 (k1) a 0,00 (k5, k8); S0 × `ce` de +0,20 a +0,009 (k ≥ 3); S0 × lexical de +0,80 a +0,36 (k8) e nunca chega perto de zero.
- **Multi-hop e `top_k`.** B − C cresce com k com o seletor satélite (oracle +0,06 em k2 a +0,14 em k8; S0 +0,04 a +0,08). Com lexical é pequeno (≤ +0,034; os ICs tocam zero em várias células). Com `ce`, é ~0 sob o oracle e +0,09 a +0,11 sob S0.
- **Por catálogo (do JSON).** O +0,009 de B − F factual com `ce` vem de dois catálogos (0,017 e 0,026) e é 0 nos outros três, em todo k ≥ 2. O B − F multi-hop com `ce` sob S0 é positivo em 4 de 5 catálogos em k ≥ 3 (de +0,09 a +0,19 em k5; o segundo catálogo fica entre −0,006 e +0,007). O B − F multi-hop `ce` sob o oracle é ≤ 0 em 5 de 5 catálogos em k5 (de −0,047 a −0,011).

## 2. A pergunta central: o seletor forte padrão (`ce`)

Com `ce`, no k padrão (5) e em k ≥ 3, factuais:

| segmentação | B − C | B − F |
|---|---|---|
| oracle | 0,000 [0,000; 0,000] | +0,009 [+0,005; +0,012] |
| S0 | 0,000 [0,000; 0,000] | +0,009 [+0,005; +0,012] |

Leitura exploratória: B não fica atrás de C (a diferença é nula no intervalo) e B fica no máximo 0,01 acima de F; a vantagem de B sobre F sob o seletor lexical (+0,16 sob o oracle, +0,41 sob S0) desaparece com `ce`, como desaparece com o satélite (+0,019 sob o oracle e 0,000 sob S0). Dois pontos afastam a leitura de "empate" puro: (a) em k = 2 sob S0, B − F é +0,024 [+0,017; +0,031], e em k = 1, +0,20: o empate só vale com orçamento de três ou mais trechos; (b) nas multi-hop, `ce` não reproduz o padrão do satélite. Sob S0, B está acima de C (+0,100 [+0,053; +0,150]) e de F (+0,088 [+0,031; +0,147]) em k = 5, mais que com o satélite (+0,071 e +0,031, o segundo com IC que inclui zero). Sob o oracle, B − C é ~0 (+0,002 [−0,024; +0,029]) e B − F é −0,028 [−0,044; −0,013]: a vantagem multi-hop do oracle com o satélite (+0,124 sobre C, +0,070 sobre F) não aparece com `ce`.

Resposta curta: nas factuais, sim: B empata com F (diferença ≤ 0,01) e não perde para C; a vantagem de B sobre F com o lexical some com um seletor forte. Nas multi-hop, a leitura depende da segmentação (S0: B acima de C e F; oracle: B no máximo igual a C e ligeiramente abaixo de F). O contraste S0 e oracle sob `ce` é mais frágil que o resto (95 perguntas, cinco catálogos; segmentador também difere entre S0 e oracle).

## 3. S1 descritivo e as regras de orçamento

S1 (40 documentos, `truncate`, seletor satélite): fact_rr B − C 0,000, B − F +0,019 [+0,014; +0,025], idêntico ao oracle. Multi-hop: B − C +0,129 [+0,084; +0,176] e B − F +0,078 [+0,032; +0,125] (oracle: +0,124 e +0,070). Com lexical: fact_rr B − C −0,255, B − F +0,161 (iguais ao oracle); multi-hop B − C +0,069 [+0,034; +0,105] e B − F +0,036 [+0,017; +0,056] (oracle: +0,034 e 0,000; S0: +0,024 e −0,001). S1 lê como o oracle, o que confirma a nota do documento principal (satura no template) e não muda nenhuma leitura. No catálogo de 200 também (B − C multi-hop satélite +0,074; B − F +0,039 [+0,013; +0,066], contra +0,046 e +0,008 do oracle).

Regras de orçamento (`standard`, `fill`, `truncate`), 40 documentos:

| célula | B − F `standard` | `fill` | `truncate` |
|---|---|---|---|
| S0 lexical, factual | +0,434 [+0,413; +0,455] | +0,413 [+0,393; +0,434] | +0,408 [+0,388; +0,428] |
| S2 lexical, factual | +0,331 [+0,309; +0,353] | +0,323 [+0,301; +0,346] | +0,314 [+0,292; +0,335] |
| S2 satélite, factual | +0,009 [+0,001; +0,017] | −0,001 [−0,010; +0,008] | −0,001 [−0,010; +0,008] |
| S0 satélite, multi-hop | +0,031 [−0,019; +0,084] | +0,025 [−0,027; +0,080] | +0,031 [−0,019; +0,085] |

B − C (oracle, S0, S2 com lexical e satélite) é igual entre as três regras até a terceira casa. As diferenças entre regras são ≤ 0,03 e só a de S2 × satélite factual atravessa zero (standard tem limite inferior em +0,001, na fronteira). No catálogo de 200, S2 × satélite factual B − F é +0,055 [+0,044; +0,067] com `standard` e `fill`, e +0,009 [−0,004; +0,024] com `truncate`: com mais distratores, a regra de orçamento muda a leitura nessa célula (a única em que isso acontece). As outras células do 200 diferem ≤ 0,03 entre regras (S0 lexical B − F: +0,504 `standard` e `truncate`, +0,484 `fill`). Nenhuma regra muda a leitura principal da seção 1 ou 2.

## 4. O catálogo de 200 contra o de 40 (regra `truncate`)

| célula, métrica | 40 documentos | 200 documentos |
|---|---|---|
| oracle × satélite, B − F factual | +0,019 [+0,014; +0,025] | +0,047 [+0,038; +0,057] |
| oracle × satélite, B − F multi-hop | +0,070 [+0,027; +0,117] | +0,008 [−0,013; +0,030] |
| S0 × satélite, B − C factual | −0,020 [−0,026; −0,014] | −0,036 [−0,043; −0,028] |
| S0 × satélite, B − F factual | −0,000 [−0,009; +0,009] | +0,017 [+0,003; +0,032] |
| S0 × satélite, B − C multi-hop | +0,071 [+0,035; +0,111] | +0,020 [−0,011; +0,052] |
| S0 × satélite, B − F multi-hop | +0,031 [−0,019; +0,085] | −0,005 [−0,042; +0,033] |
| S2 × satélite, B − C factual | −0,020 [−0,027; −0,014] | −0,038 [−0,046; −0,030] |
| S2 × satélite, B − F factual | −0,001 [−0,010; +0,008] | +0,009 [−0,004; +0,024] |
| oracle × lexical, B − C factual | −0,255 [−0,268; −0,242] | −0,350 [−0,362; −0,339] |
| oracle × lexical, B − F factual | +0,161 [+0,145; +0,177] | +0,075 [+0,068; +0,081] |
| S0 × lexical, B − C factual | −0,079 [−0,093; −0,066] | 0,000 [0,000; 0,000] |
| S0 × lexical, B − F factual | +0,408 [+0,388; +0,428] | +0,504 [+0,489; +0,518] |
| S2 × lexical, B − C factual | −0,150 [−0,166; −0,134] | −0,068 [−0,081; −0,056] |
| S2 × lexical, B − F factual | +0,314 [+0,292; +0,335] | +0,430 [+0,415; +0,445] |

Além do que o documento principal já diz (B − C multi-hop cai, B − C lexical sob o oracle piora, B − F lexical continua grande):

- B − F multi-hop com o satélite some sob o oracle (+0,070 vira +0,008, IC que inclui zero) e S0 e S2 continuam inconclusivos.
- Com o satélite, B − C factual piora de −0,02 para −0,04 (continua dentro de δ = 0,05, mas é o dobro) e B − F factual sobe de ~0 para +0,01 a +0,05 (S2 com `truncate`: inclui zero).
- B − F lexical não segue um sentido: cai sob o oracle (+0,161 para +0,075) e sobe sob S0 e S2 (+0,408 para +0,504; +0,314 para +0,430).
- B − C lexical melhora sob S0 (−0,079 para 0,000) e sob S2 (−0,150 para −0,068) e piora sob o oracle (−0,255 para −0,350): o sinal de "mais distratores" muda com a segmentação.
- Não há células `ce` nem `top_k` no catálogo de 200, então a pergunta central (seção 2) não tem contrapartida lá.

## 5. O que pode entrar no paper e o que é ruído

Entra como achado exploratório (com os intervalos, marcado como sem teste e sem correção):

1. Nas factuais, com um seletor forte (satélite ou `ce`), B ≈ F e B não fica atrás de C com orçamento de três ou mais trechos; com seletor lexical, B é muito melhor que F e pior que C. Isso reforça o item 1 do documento principal ("o seletor pesa mais que a unidade") com um segundo seletor forte, independente do satélite, e corresponde ao padrão por `top_k` (B − F factual cai com k, mais depressa com seletores melhores).
2. B − F e B − C nas factuais mudam de sinal ou somem quando o orçamento é de um ou dois trechos; o resultado vale em k ≥ 3.
3. As regras de orçamento (`standard`, `fill`, `truncate`) e S1 não alteram a leitura nas células de 40 documentos.

Ruído, ou fraco demais para ir além de nota de rodapé:

- O contraste S0 × oracle das multi-hop com `ce` (B acima sob S0, B ≤ F sob o oracle): 95 perguntas, cinco catálogos, o catálogo 2 não segue; é uma hipótese para a 2b, não um achado.
- O +0,009 de B − F factual com `ce` (dois de cinco catálogos; IC estreito, mas sem estabilidade por catálogo).
- Qualquer leitura de k = 1 (efeito de orçamento mínimo, com C fora do teto).
- Os sinais do catálogo de 200 (uma semente, uma rodada, sem heterogeneidade entre catálogos): vale como ordem de grandeza, e mudança de sinal em células de IC largo (multi-hop) não deve ser citada como "o efeito do tamanho do catálogo".
- A diferença `standard` × `fill` × `truncate` do catálogo de 200 em S2 × satélite: uma única célula, uma semente.
