# Análise confirmatória da fase 2a

Corpora: c2a_20261201 (40 documentos), c2a_20261202 (40 documentos), c2a_20261203 (40 documentos), c2a_20261204 (40 documentos), c2a_20261205 (40 documentos). Regra confirmatória: `truncate`. Semente 20260915; 50000 reamostras nas células confirmatórias, 10000 no resto. Bootstrap por documento estratificado por corpus. δ = 0.05.

## Família `fact_rr@factual` (Holm sobre 12 células)

| célula | regra | B − | Δ | IC 95% | p | p Holm | IC 90% | p TOST Holm | leitura | sinal estável | meta-análise (HK) | τ | I² | dois estágios |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| g-oracle-laya | truncate | C | +0.000 | [+0.000, +0.000] | <0,0001 (unilateral, H0 Δ ≤ −δ) | 0,0002 | - | - | B não inferior | sim (5/5) | +0.000 [+0.000, +0.000] (inclui zero) | 0.000 | 0.00 | [+0.000, +0.000] |
| g-oracle-laya | truncate | F | +0.019 | [+0.014, +0.025] | <0,0001 | 0,0002 | [+0.015, +0.024] | 0,0001 | B acima (e equivalente) (dependente do catálogo) | não (2/5) | +0.000 [-0.000, +0.000] (inclui zero) | 0.000 | 0.91 | [+0.000, +0.042] |
| g-oracle-lexical | truncate | C | -0.255 | [-0.268, -0.242] | 1,0000 (unilateral, H0 Δ ≤ −δ) | 1,0000 | - | - | inferioridade não descartada (IC 95% todo abaixo de zero) | não (0/5) | -0.256 [-0.328, -0.184] | 0.063 | 0.95 | [-0.302, -0.210] |
| g-oracle-lexical | truncate | F | +0.161 | [+0.145, +0.177] | <0,0001 | 0,0002 | [+0.148, +0.174] | 1,0000 | B acima | sim (5/5) | +0.158 [+0.086, +0.231] | 0.055 | 0.92 | [+0.113, +0.209] |
| g-s0-own-laya | truncate | C | -0.020 | [-0.026, -0.014] | <0,0001 (unilateral, H0 Δ ≤ −δ) | 0,0002 | - | - | B não inferior (IC 95% todo abaixo de zero) | sim (4/5) | -0.000 [-0.000, +0.000] (inclui zero) | 0.000 | 0.90 | [-0.048, -0.002] |
| g-s0-own-laya | truncate | F | -0.000 | [-0.009, +0.009] | 0,9782 | 1,0000 | [-0.008, +0.007] | 0,0001 | equivalente | não (3/5) | -0.000 [-0.030, +0.029] (inclui zero) | 0.012 | 0.88 | [-0.021, +0.025] |
| g-s0-own-lexical | truncate | C | -0.079 | [-0.093, -0.066] | 1,0000 (unilateral, H0 Δ ≤ −δ) | 1,0000 | - | - | inferioridade não descartada (IC 95% todo abaixo de zero) | não (1/5) | -0.078 [-0.124, -0.032] | 0.033 | 0.84 | [-0.112, -0.049] |
| g-s0-own-lexical | truncate | F | +0.408 | [+0.388, +0.428] | <0,0001 | 0,0002 | [+0.391, +0.425] | 1,0000 | B acima | sim (5/5) | +0.407 [+0.347, +0.467] | 0.042 | 0.77 | [+0.366, +0.450] |
| g-s2-own-laya | truncate | C | -0.020 | [-0.027, -0.014] | <0,0001 (unilateral, H0 Δ ≤ −δ) | 0,0002 | - | - | B não inferior (IC 95% todo abaixo de zero) | sim (5/5) | -0.000 [-0.000, +0.000] (inclui zero) | 0.000 | 0.90 | [-0.037, -0.005] |
| g-s2-own-laya | truncate | F | -0.001 | [-0.010, +0.008] | 0,8540 | 1,0000 | [-0.009, +0.007] | 0,0001 | equivalente | não (2/5) | -0.001 [-0.042, +0.039] (inclui zero) | 0.023 | 0.91 | [-0.027, +0.027] |
| g-s2-own-lexical | truncate | C | -0.150 | [-0.166, -0.134] | 1,0000 (unilateral, H0 Δ ≤ −δ) | 1,0000 | - | - | inferioridade não descartada (IC 95% todo abaixo de zero) | não (0/5) | -0.148 [-0.197, -0.098] | 0.031 | 0.76 | [-0.189, -0.117] |
| g-s2-own-lexical | truncate | F | +0.314 | [+0.292, +0.335] | <0,0001 | 0,0002 | [+0.296, +0.332] | 1,0000 | B acima | sim (5/5) | +0.313 [+0.240, +0.386] | 0.057 | 0.85 | [+0.261, +0.362] |

## Família `contained_rr@factual` (Holm sobre 12 células)

| célula | regra | B − | Δ | IC 95% | p | p Holm | IC 90% | p TOST Holm | leitura | sinal estável | meta-análise (HK) | τ | I² | dois estágios |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| g-oracle-laya | truncate | C | -0.057 | [-0.085, -0.030] | <0,0001 | 0,0002 | [-0.080, -0.034] | 1,0000 | B abaixo | sim (5/5) | -0.057 [-0.059, -0.055] | 0.000 | 0.00 | [-0.085, -0.030] |
| g-oracle-laya | truncate | F | -0.002 | [-0.031, +0.030] | 0,8926 | 1,0000 | [-0.027, +0.024] | 0,0073 | equivalente | não (3/5) | -0.002 [-0.010, +0.006] (inclui zero) | 0.000 | 0.00 | [-0.032, +0.030] |
| g-oracle-lexical | truncate | C | -0.136 | [-0.172, -0.102] | <0,0001 | 0,0002 | [-0.166, -0.108] | 1,0000 | B abaixo | sim (5/5) | -0.136 [-0.155, -0.116] | 0.000 | 0.00 | [-0.174, -0.100] |
| g-oracle-lexical | truncate | F | +0.031 | [+0.015, +0.048] | <0,0001 | 0,0006 | [+0.018, +0.046] | 0,1478 | B acima | sim (5/5) | +0.027 [+0.009, +0.045] | 0.000 | 0.00 | [+0.013, +0.053] |
| g-s0-own-laya | truncate | C | -0.048 | [-0.086, -0.012] | 0,0094 | 0,0470 | [-0.080, -0.018] | 1,0000 | B abaixo | sim (5/5) | -0.049 [-0.059, -0.038] | 0.000 | 0.00 | [-0.087, -0.012] |
| g-s0-own-laya | truncate | F | -0.000 | [-0.029, +0.029] | 0,9994 | 1,0000 | [-0.024, +0.024] | 0,0048 | equivalente | não (3/5) | +0.001 [-0.009, +0.011] (inclui zero) | 0.000 | 0.00 | [-0.030, +0.029] |
| g-s0-own-lexical | truncate | C | -0.049 | [-0.093, -0.008] | 0,0184 | 0,0738 | [-0.086, -0.015] | 1,0000 | inconclusiva | não (5/5) | -0.050 [-0.063, -0.037] | 0.000 | 0.00 | [-0.095, -0.007] |
| g-s0-own-lexical | truncate | F | +0.090 | [+0.064, +0.116] | <0,0001 | 0,0002 | [+0.068, +0.111] | 1,0000 | B acima | sim (5/5) | +0.087 [+0.072, +0.103] | 0.000 | 0.00 | [+0.063, +0.118] |
| g-s2-own-laya | truncate | C | -0.050 | [-0.084, -0.016] | 0,0029 | 0,0173 | [-0.078, -0.022] | 1,0000 | B abaixo | sim (5/5) | -0.049 [-0.059, -0.040] | 0.000 | 0.00 | [-0.086, -0.016] |
| g-s2-own-laya | truncate | F | +0.002 | [-0.027, +0.031] | 0,8953 | 1,0000 | [-0.022, +0.027] | 0,0073 | equivalente | não (2/5) | +0.001 [-0.009, +0.010] (inclui zero) | 0.000 | 0.00 | [-0.026, +0.032] |
| g-s2-own-lexical | truncate | C | -0.066 | [-0.106, -0.029] | 0,0002 | 0,0017 | [-0.099, -0.034] | 1,0000 | B abaixo | sim (5/5) | -0.066 [-0.079, -0.053] | 0.000 | 0.00 | [-0.108, -0.027] |
| g-s2-own-lexical | truncate | F | +0.077 | [+0.053, +0.101] | <0,0001 | 0,0002 | [+0.057, +0.097] | 1,0000 | B acima | sim (5/5) | +0.077 [+0.057, +0.098] | 0.000 | 0.00 | [+0.049, +0.105] |

## Família `fact_set_rr@multi_hop` (Holm sobre 12 células)

| célula | regra | B − | Δ | IC 95% | p | p Holm | IC 90% | p TOST Holm | leitura | sinal estável | meta-análise (HK) | τ | I² | dois estágios |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| g-oracle-laya | truncate | C | +0.124 | [+0.081, +0.169] | <0,0001 | 0,0002 | [+0.088, +0.161] | 1,0000 | B acima | sim (5/5) | +0.120 [+0.097, +0.144] | 0.000 | 0.00 | [+0.079, +0.175] |
| g-oracle-laya | truncate | F | +0.070 | [+0.027, +0.117] | 0,0009 | 0,0083 | [+0.033, +0.109] | 1,0000 | B acima | sim (5/5) | +0.040 [+0.004, +0.076] | 0.000 | 0.00 | [+0.022, +0.130] |
| g-oracle-lexical | truncate | C | +0.034 | [+0.004, +0.068] | 0,0240 | 0,1923 | [+0.009, +0.062] | 0,9997 | inconclusiva | não (4/5) | +0.018 [-0.025, +0.061] (inclui zero) | 0.024 | 0.46 | [-0.001, +0.078] |
| g-oracle-lexical | truncate | F | -0.000 | [-0.028, +0.028] | 0,9776 | 1,0000 | [-0.023, +0.024] | 0,0070 | equivalente | não (3/5) | -0.013 [-0.040, +0.015] (inclui zero) | 0.000 | 0.00 | [-0.032, +0.045] |
| g-s0-own-laya | truncate | C | +0.071 | [+0.035, +0.111] | 0,0001 | 0,0012 | [+0.040, +0.104] | 1,0000 | B acima | sim (5/5) | +0.072 [+0.001, +0.142] | 0.034 | 0.40 | [+0.022, +0.142] |
| g-s0-own-laya | truncate | F | +0.031 | [-0.019, +0.085] | 0,2414 | 1,0000 | [-0.012, +0.076] | 1,0000 | inconclusiva | não (5/5) | +0.015 [-0.018, +0.049] (inclui zero) | 0.000 | 0.00 | [-0.023, +0.106] |
| g-s0-own-lexical | truncate | C | +0.024 | [+0.001, +0.048] | 0,0416 | 0,2915 | [+0.004, +0.044] | 0,1334 | inconclusiva | não (4/5) | +0.003 [-0.009, +0.016] (inclui zero) | 0.005 | 0.08 | [-0.001, +0.053] |
| g-s0-own-lexical | truncate | F | -0.001 | [-0.024, +0.022] | 0,9406 | 1,0000 | [-0.020, +0.018] | 0,0005 | equivalente | não (2/5) | -0.000 [-0.040, +0.039] (inclui zero) | 0.020 | 0.42 | [-0.036, +0.038] |
| g-s2-own-laya | truncate | C | +0.078 | [+0.040, +0.119] | <0,0001 | 0,0009 | [+0.045, +0.112] | 1,0000 | B acima | sim (5/5) | +0.074 [+0.002, +0.145] | 0.040 | 0.51 | [+0.024, +0.154] |
| g-s2-own-laya | truncate | F | +0.026 | [-0.018, +0.071] | 0,2446 | 1,0000 | [-0.011, +0.064] | 0,9911 | inconclusiva | não (4/5) | +0.008 [-0.022, +0.039] (inclui zero) | 0.000 | 0.00 | [-0.022, +0.100] |
| g-s2-own-lexical | truncate | C | +0.016 | [-0.006, +0.041] | 0,1804 | 1,0000 | [-0.003, +0.036] | 0,0439 | equivalente | não (3/5) | +0.000 [-0.031, +0.032] (inclui zero) | 0.016 | 0.43 | [-0.014, +0.057] |
| g-s2-own-lexical | truncate | F | -0.003 | [-0.033, +0.030] | 0,8447 | 1,0000 | [-0.029, +0.025] | 0,0130 | equivalente | não (1/5) | -0.002 [-0.041, +0.037] (inclui zero) | 0.018 | 0.38 | [-0.046, +0.047] |

## Células sem poder para equivalência (margem que o TOST pediria acima de δ)

Margem com 80% de poder sob diferença nula: 2,93·SE sem ajuste; entre colchetes, (z₁₋₀,₀₅/m + z₀,₉)·SE no pior caso do Holm de TOST, com m as células bilaterais da família: `fact_rr@factual` m = 6, 3,68·SE; `contained_rr@factual` m = 12, 3,92·SE; `fact_set_rr@multi_hop` m = 12, 3,92·SE.

- contained_rr@factual g-oracle-laya B-C (truncate): 0.041 [0.055]
- fact_set_rr@multi_hop g-oracle-laya B-C (truncate): 0.065 [0.087]
- contained_rr@factual g-oracle-laya B-F (truncate): 0.045 [0.061]
- fact_set_rr@multi_hop g-oracle-laya B-F (truncate): 0.067 [0.090]
- contained_rr@factual g-oracle-lexical B-C (truncate): 0.052 [0.070]
- fact_set_rr@multi_hop g-oracle-lexical B-C (truncate): 0.048 [0.064]
- fact_set_rr@multi_hop g-oracle-lexical B-F (truncate): 0.042 [0.056]
- contained_rr@factual g-s0-own-laya B-C (truncate): 0.055 [0.074]
- fact_set_rr@multi_hop g-s0-own-laya B-C (truncate): 0.057 [0.076]
- contained_rr@factual g-s0-own-laya B-F (truncate): 0.043 [0.057]
- fact_set_rr@multi_hop g-s0-own-laya B-F (truncate): 0.078 [0.104]
- contained_rr@factual g-s0-own-lexical B-C (truncate): 0.064 [0.085]
- contained_rr@factual g-s0-own-lexical B-F (truncate): 0.039 [0.052]
- contained_rr@factual g-s2-own-laya B-C (truncate): 0.051 [0.068]
- fact_set_rr@multi_hop g-s2-own-laya B-C (truncate): 0.059 [0.079]
- contained_rr@factual g-s2-own-laya B-F (truncate): 0.043 [0.058]
- fact_set_rr@multi_hop g-s2-own-laya B-F (truncate): 0.066 [0.089]
- contained_rr@factual g-s2-own-lexical B-C (truncate): 0.058 [0.077]
- fact_set_rr@multi_hop g-s2-own-lexical B-F (truncate): 0.047 [0.063]

## Discordâncias entre `fact_rr` e `contained_rr` (82 de 184 células com sinal ou leitura diferentes)

Por braço, perguntas factuais em que as duas métricas creditam posições diferentes: (a) `fact_rr` > `contained_rr`, fato achado fora da página esperada; (b) `contained_rr` > `fact_rr`, página esperada sem a frase.

| célula | regra | B − | fact_rr | contained_rr | leitura fact_rr | leitura contained_rr | difere | braço | discordantes | (a) | (b) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| g-oracle-laya | truncate | C | +0.000 | -0.057 | B não inferior | B abaixo | sim | B | 1056/1176 | 1056 | 0 |
| g-oracle-laya | truncate | C | +0.000 | -0.057 | B não inferior | B abaixo | sim | C | 1056/1176 | 1056 | 0 |
| g-oracle-laya | truncate | F | +0.019 | -0.002 | B acima | equivalente | sim | B | 1056/1176 | 1056 | 0 |
| g-oracle-laya | truncate | F | +0.019 | -0.002 | B acima | equivalente | sim | F | 1056/1176 | 1056 | 0 |
| g-oracle-lexical | truncate | C | -0.255 | -0.136 | inferioridade não descartada | B abaixo | não | B | 1045/1176 | 1045 | 0 |
| g-oracle-lexical | truncate | C | -0.255 | -0.136 | inferioridade não descartada | B abaixo | não | C | 1056/1176 | 1056 | 0 |
| g-oracle-lexical | truncate | F | +0.161 | +0.031 | B acima | B acima | não | B | 1045/1176 | 1045 | 0 |
| g-oracle-lexical | truncate | F | +0.161 | +0.031 | B acima | B acima | não | F | 1056/1176 | 1056 | 0 |
| g-s0-own-laya | truncate | C | -0.020 | -0.048 | B não inferior | B abaixo | sim | B | 1056/1176 | 1055 | 1 |
| g-s0-own-laya | truncate | C | -0.020 | -0.048 | B não inferior | B abaixo | sim | C | 1056/1176 | 1056 | 0 |
| g-s0-own-laya | truncate | F | -0.000 | -0.000 | equivalente | equivalente | não | B | 1056/1176 | 1055 | 1 |
| g-s0-own-laya | truncate | F | -0.000 | -0.000 | equivalente | equivalente | não | F | 1056/1176 | 1056 | 0 |
| g-s0-own-lexical | truncate | C | -0.079 | -0.049 | inferioridade não descartada | inconclusiva | não | B | 1024/1176 | 1012 | 12 |
| g-s0-own-lexical | truncate | C | -0.079 | -0.049 | inferioridade não descartada | inconclusiva | não | C | 1056/1176 | 1056 | 0 |
| g-s0-own-lexical | truncate | F | +0.408 | +0.090 | B acima | B acima | não | B | 1024/1176 | 1012 | 12 |
| g-s0-own-lexical | truncate | F | +0.408 | +0.090 | B acima | B acima | não | F | 790/1176 | 775 | 15 |
| g-s2-own-laya | truncate | C | -0.020 | -0.050 | B não inferior | B abaixo | sim | B | 1057/1176 | 1055 | 2 |
| g-s2-own-laya | truncate | C | -0.020 | -0.050 | B não inferior | B abaixo | sim | C | 1056/1176 | 1056 | 0 |
| g-s2-own-laya | truncate | F | -0.001 | +0.002 | equivalente | equivalente | sim | B | 1057/1176 | 1055 | 2 |
| g-s2-own-laya | truncate | F | -0.001 | +0.002 | equivalente | equivalente | sim | F | 1056/1176 | 1056 | 0 |
| g-s2-own-lexical | truncate | C | -0.150 | -0.066 | inferioridade não descartada | B abaixo | não | B | 997/1176 | 975 | 22 |
| g-s2-own-lexical | truncate | C | -0.150 | -0.066 | inferioridade não descartada | B abaixo | não | C | 1056/1176 | 1056 | 0 |
| g-s2-own-lexical | truncate | F | +0.314 | +0.077 | B acima | B acima | não | B | 997/1176 | 975 | 22 |
| g-s2-own-lexical | truncate | F | +0.314 | +0.077 | B acima | B acima | não | F | 891/1176 | 880 | 11 |

## Curvas confirmatórias (8; Holm sobre elas)

| segmentador | seletor | B − | p da curva | p Holm | banda cruza 0 | cruzamento (posição, IC 95%) | sem cruzamento |
|---|---|---|---|---|---|---|---|
| s0 | laya | C | 1,0000 | 1,0000 | não | nenhum | 100.0% |
| s0 | laya | F | 0,7068 | 1,0000 | não | 0.461 [0.253, acima da grade] (negative_to_positive); 0.937 [abaixo da grade, 3.17] (positive_to_negative); 2.33 [abaixo da grade, acima da grade] (negative_to_positive); 3.09 [abaixo da grade, acima da grade] (positive_to_negative) | 9.8% |
| s0 | lexical | C | 1,0000 | 1,0000 | não | nenhum | 100.0% |
| s0 | lexical | F | 1,0000 | 1,0000 | não | nenhum | 100.0% |
| s2 | laya | C | 1,0000 | 1,0000 | não | nenhum | 100.0% |
| s2 | laya | F | 1,0000 | 1,0000 | não | 3.95 [0.806, acima da grade] (negative_to_positive) | 40.7% |
| s2 | lexical | C | 1,0000 | 1,0000 | não | nenhum | 100.0% |
| s2 | lexical | F | 1,0000 | 1,0000 | não | nenhum | 100.0% |

## Descritivas, ablação e exploratórias (intervalo, sem teste; `fact_rr` factuais e `fact_set_rr`; 344 de 920 linhas)

| célula | regra | B − | métrica | estatuto | Δ | IC 95% | perguntas |
|---|---|---|---|---|---|---|---|
| s-ce-oracle-k01 | truncate | C | fact_rr@factual | exploratory | +0.000 | [+0.000, +0.000] | 1176 |
| s-ce-oracle-k01 | truncate | C | fact_set_rr@multi_hop | exploratory | -0.008 | [-0.021, +0.000] | 95 |
| s-ce-oracle-k01 | truncate | F | fact_rr@factual | exploratory | +0.009 | [+0.005, +0.012] | 1176 |
| s-ce-oracle-k01 | truncate | F | fact_set_rr@multi_hop | exploratory | +0.000 | [+0.000, +0.000] | 95 |
| s-ce-oracle-k02 | truncate | C | fact_rr@factual | exploratory | +0.000 | [+0.000, +0.000] | 1176 |
| s-ce-oracle-k02 | truncate | C | fact_set_rr@multi_hop | exploratory | -0.002 | [-0.021, +0.019] | 95 |
| s-ce-oracle-k02 | truncate | F | fact_rr@factual | exploratory | +0.009 | [+0.005, +0.012] | 1176 |
| s-ce-oracle-k02 | truncate | F | fact_set_rr@multi_hop | exploratory | -0.013 | [-0.030, +0.000] | 95 |
| s-ce-oracle-k03 | truncate | C | fact_rr@factual | exploratory | +0.000 | [+0.000, +0.000] | 1176 |
| s-ce-oracle-k03 | truncate | C | fact_set_rr@multi_hop | exploratory | -0.006 | [-0.027, +0.018] | 95 |
| s-ce-oracle-k03 | truncate | F | fact_rr@factual | exploratory | +0.009 | [+0.005, +0.012] | 1176 |
| s-ce-oracle-k03 | truncate | F | fact_set_rr@multi_hop | exploratory | -0.021 | [-0.037, -0.007] | 95 |
| s-ce-oracle-k05 | truncate | C | fact_rr@factual | exploratory | +0.000 | [+0.000, +0.000] | 1176 |
| s-ce-oracle-k05 | truncate | C | fact_set_rr@multi_hop | exploratory | +0.002 | [-0.024, +0.029] | 95 |
| s-ce-oracle-k05 | truncate | F | fact_rr@factual | exploratory | +0.009 | [+0.005, +0.012] | 1176 |
| s-ce-oracle-k05 | truncate | F | fact_set_rr@multi_hop | exploratory | -0.028 | [-0.044, -0.013] | 95 |
| s-ce-oracle-k08 | truncate | C | fact_rr@factual | exploratory | +0.000 | [+0.000, +0.000] | 1176 |
| s-ce-oracle-k08 | truncate | C | fact_set_rr@multi_hop | exploratory | +0.009 | [-0.019, +0.038] | 95 |
| s-ce-oracle-k08 | truncate | F | fact_rr@factual | exploratory | +0.009 | [+0.005, +0.012] | 1176 |
| s-ce-oracle-k08 | truncate | F | fact_set_rr@multi_hop | exploratory | -0.021 | [-0.034, -0.008] | 95 |
| g-oracle-laya | fill | C | fact_rr@factual | ablation | +0.000 | [+0.000, +0.000] | 1176 |
| g-oracle-laya | fill | C | fact_set_rr@multi_hop | ablation | +0.122 | [+0.079, +0.167] | 95 |
| g-oracle-laya | fill | F | fact_rr@factual | ablation | +0.019 | [+0.014, +0.025] | 1176 |
| g-oracle-laya | fill | F | fact_set_rr@multi_hop | ablation | +0.071 | [+0.028, +0.118] | 95 |
| g-oracle-laya | standard | C | fact_rr@factual | ablation | +0.000 | [+0.000, +0.000] | 1176 |
| g-oracle-laya | standard | C | fact_set_rr@multi_hop | ablation | +0.124 | [+0.080, +0.169] | 95 |
| g-oracle-laya | standard | F | fact_rr@factual | ablation | +0.019 | [+0.014, +0.025] | 1176 |
| g-oracle-laya | standard | F | fact_set_rr@multi_hop | ablation | +0.071 | [+0.028, +0.118] | 95 |
| s-laya-oracle-k01 | truncate | C | fact_rr@factual | exploratory | +0.000 | [+0.000, +0.000] | 1176 |
| s-laya-oracle-k01 | truncate | C | fact_set_rr@multi_hop | exploratory | -0.008 | [-0.021, +0.000] | 95 |
| s-laya-oracle-k01 | truncate | F | fact_rr@factual | exploratory | +0.021 | [+0.015, +0.028] | 1176 |
| s-laya-oracle-k01 | truncate | F | fact_set_rr@multi_hop | exploratory | -0.029 | [-0.052, -0.010] | 95 |
| s-laya-oracle-k02 | truncate | C | fact_rr@factual | exploratory | +0.000 | [+0.000, +0.000] | 1176 |
| s-laya-oracle-k02 | truncate | C | fact_set_rr@multi_hop | exploratory | +0.061 | [+0.021, +0.104] | 95 |
| s-laya-oracle-k02 | truncate | F | fact_rr@factual | exploratory | +0.019 | [+0.014, +0.025] | 1176 |
| s-laya-oracle-k02 | truncate | F | fact_set_rr@multi_hop | exploratory | +0.024 | [-0.020, +0.069] | 95 |
| s-laya-oracle-k03 | truncate | C | fact_rr@factual | exploratory | +0.000 | [+0.000, +0.000] | 1176 |
| s-laya-oracle-k03 | truncate | C | fact_set_rr@multi_hop | exploratory | +0.081 | [+0.034, +0.132] | 95 |
| s-laya-oracle-k03 | truncate | F | fact_rr@factual | exploratory | +0.019 | [+0.014, +0.025] | 1176 |
| s-laya-oracle-k03 | truncate | F | fact_set_rr@multi_hop | exploratory | +0.032 | [-0.018, +0.084] | 95 |
| s-laya-oracle-k08 | truncate | C | fact_rr@factual | exploratory | +0.000 | [+0.000, +0.000] | 1176 |
| s-laya-oracle-k08 | truncate | C | fact_set_rr@multi_hop | exploratory | +0.142 | [+0.103, +0.182] | 95 |
| s-laya-oracle-k08 | truncate | F | fact_rr@factual | exploratory | +0.019 | [+0.014, +0.025] | 1176 |
| s-laya-oracle-k08 | truncate | F | fact_set_rr@multi_hop | exploratory | +0.093 | [+0.051, +0.138] | 95 |
| g-oracle-lexical | fill | C | fact_rr@factual | ablation | -0.255 | [-0.268, -0.242] | 1176 |
| g-oracle-lexical | fill | C | fact_set_rr@multi_hop | ablation | +0.033 | [+0.003, +0.067] | 95 |
| g-oracle-lexical | fill | F | fact_rr@factual | ablation | +0.161 | [+0.145, +0.177] | 1176 |
| g-oracle-lexical | fill | F | fact_set_rr@multi_hop | ablation | +0.003 | [-0.023, +0.031] | 95 |
| g-oracle-lexical | standard | C | fact_rr@factual | ablation | -0.255 | [-0.268, -0.242] | 1176 |
| g-oracle-lexical | standard | C | fact_set_rr@multi_hop | ablation | +0.034 | [+0.004, +0.068] | 95 |
| g-oracle-lexical | standard | F | fact_rr@factual | ablation | +0.161 | [+0.145, +0.177] | 1176 |
| g-oracle-lexical | standard | F | fact_set_rr@multi_hop | ablation | +0.003 | [-0.023, +0.031] | 95 |
| s-lexical-oracle-k01 | truncate | C | fact_rr@factual | exploratory | -0.442 | [-0.465, -0.419] | 1176 |
| s-lexical-oracle-k01 | truncate | C | fact_set_rr@multi_hop | exploratory | -0.003 | [-0.009, +0.000] | 95 |
| s-lexical-oracle-k01 | truncate | F | fact_rr@factual | exploratory | +0.170 | [+0.150, +0.191] | 1176 |
| s-lexical-oracle-k01 | truncate | F | fact_set_rr@multi_hop | exploratory | +0.000 | [+0.000, +0.000] | 95 |
| s-lexical-oracle-k02 | truncate | C | fact_rr@factual | exploratory | -0.304 | [-0.321, -0.287] | 1176 |
| s-lexical-oracle-k02 | truncate | C | fact_set_rr@multi_hop | exploratory | +0.014 | [-0.012, +0.045] | 95 |
| s-lexical-oracle-k02 | truncate | F | fact_rr@factual | exploratory | +0.179 | [+0.162, +0.196] | 1176 |
| s-lexical-oracle-k02 | truncate | F | fact_set_rr@multi_hop | exploratory | -0.005 | [-0.031, +0.021] | 95 |
| s-lexical-oracle-k03 | truncate | C | fact_rr@factual | exploratory | -0.264 | [-0.278, -0.250] | 1176 |
| s-lexical-oracle-k03 | truncate | C | fact_set_rr@multi_hop | exploratory | +0.032 | [+0.003, +0.065] | 95 |
| s-lexical-oracle-k03 | truncate | F | fact_rr@factual | exploratory | +0.174 | [+0.158, +0.191] | 1176 |
| s-lexical-oracle-k03 | truncate | F | fact_set_rr@multi_hop | exploratory | +0.006 | [-0.020, +0.034] | 95 |
| s-lexical-oracle-k08 | truncate | C | fact_rr@factual | exploratory | -0.253 | [-0.266, -0.240] | 1176 |
| s-lexical-oracle-k08 | truncate | C | fact_set_rr@multi_hop | exploratory | +0.034 | [+0.003, +0.067] | 95 |
| s-lexical-oracle-k08 | truncate | F | fact_rr@factual | exploratory | +0.163 | [+0.147, +0.178] | 1176 |
| s-lexical-oracle-k08 | truncate | F | fact_set_rr@multi_hop | exploratory | +0.003 | [-0.023, +0.029] | 95 |
| s-ce-s0-k01 | truncate | C | fact_rr@factual | exploratory | +0.133 | [+0.114, +0.152] | 1176 |
| s-ce-s0-k01 | truncate | C | fact_set_rr@multi_hop | exploratory | +0.053 | [+0.012, +0.098] | 95 |
| s-ce-s0-k01 | truncate | F | fact_rr@factual | exploratory | +0.202 | [+0.182, +0.223] | 1176 |
| s-ce-s0-k01 | truncate | F | fact_set_rr@multi_hop | exploratory | +0.053 | [+0.012, +0.098] | 95 |
| s-ce-s0-k02 | truncate | C | fact_rr@factual | exploratory | +0.000 | [+0.000, +0.000] | 1176 |
| s-ce-s0-k02 | truncate | C | fact_set_rr@multi_hop | exploratory | +0.087 | [+0.040, +0.138] | 95 |
| s-ce-s0-k02 | truncate | F | fact_rr@factual | exploratory | +0.024 | [+0.017, +0.031] | 1176 |
| s-ce-s0-k02 | truncate | F | fact_set_rr@multi_hop | exploratory | +0.079 | [+0.029, +0.132] | 95 |
| s-ce-s0-k03 | truncate | C | fact_rr@factual | exploratory | +0.000 | [+0.000, +0.000] | 1176 |
| s-ce-s0-k03 | truncate | C | fact_set_rr@multi_hop | exploratory | +0.092 | [+0.044, +0.142] | 95 |
| s-ce-s0-k03 | truncate | F | fact_rr@factual | exploratory | +0.009 | [+0.005, +0.012] | 1176 |
| s-ce-s0-k03 | truncate | F | fact_set_rr@multi_hop | exploratory | +0.092 | [+0.036, +0.150] | 95 |
| s-ce-s0-k05 | truncate | C | fact_rr@factual | exploratory | +0.000 | [+0.000, +0.000] | 1176 |
| s-ce-s0-k05 | truncate | C | fact_set_rr@multi_hop | exploratory | +0.100 | [+0.053, +0.150] | 95 |
| s-ce-s0-k05 | truncate | F | fact_rr@factual | exploratory | +0.009 | [+0.005, +0.012] | 1176 |
| s-ce-s0-k05 | truncate | F | fact_set_rr@multi_hop | exploratory | +0.088 | [+0.031, +0.147] | 95 |
| s-ce-s0-k08 | truncate | C | fact_rr@factual | exploratory | +0.000 | [+0.000, +0.000] | 1176 |
| s-ce-s0-k08 | truncate | C | fact_set_rr@multi_hop | exploratory | +0.112 | [+0.067, +0.160] | 95 |
| s-ce-s0-k08 | truncate | F | fact_rr@factual | exploratory | +0.009 | [+0.005, +0.012] | 1176 |
| s-ce-s0-k08 | truncate | F | fact_set_rr@multi_hop | exploratory | +0.087 | [+0.035, +0.143] | 95 |
| g-s0-r0.25-laya | truncate | C | fact_rr@factual | curve_point | -0.025 | [-0.032, -0.018] | 1176 |
| g-s0-r0.25-laya | truncate | C | fact_set_rr@multi_hop | curve_point | +0.395 | [+0.324, +0.464] | 95 |
| g-s0-r0.25-laya | truncate | F | fact_rr@factual | curve_point | -0.006 | [-0.015, +0.004] | 1176 |
| g-s0-r0.25-laya | truncate | F | fact_set_rr@multi_hop | curve_point | +0.347 | [+0.261, +0.431] | 95 |
| g-s0-r0.75-laya | truncate | C | fact_rr@factual | curve_point | -0.015 | [-0.020, -0.011] | 1176 |
| g-s0-r0.75-laya | truncate | C | fact_set_rr@multi_hop | curve_point | +0.304 | [+0.246, +0.364] | 95 |
| g-s0-r0.75-laya | truncate | F | fact_rr@factual | curve_point | +0.004 | [-0.003, +0.012] | 1176 |
| g-s0-r0.75-laya | truncate | F | fact_set_rr@multi_hop | curve_point | +0.252 | [+0.180, +0.323] | 95 |
| g-s0-r1-laya | truncate | C | fact_rr@factual | curve_point | -0.021 | [-0.027, -0.015] | 1176 |
| g-s0-r1-laya | truncate | C | fact_set_rr@multi_hop | curve_point | +0.268 | [+0.205, +0.334] | 95 |
| g-s0-r1-laya | truncate | F | fact_rr@factual | curve_point | -0.001 | [-0.010, +0.007] | 1176 |
| g-s0-r1-laya | truncate | F | fact_set_rr@multi_hop | curve_point | +0.214 | [+0.137, +0.289] | 95 |
| s-laya-s0-k01 | truncate | C | fact_rr@factual | exploratory | +0.644 | [+0.608, +0.678] | 1176 |
| s-laya-s0-k01 | truncate | C | fact_set_rr@multi_hop | exploratory | +0.016 | [+0.000, +0.041] | 95 |
| s-laya-s0-k01 | truncate | F | fact_rr@factual | exploratory | +0.664 | [+0.629, +0.698] | 1176 |
| s-laya-s0-k01 | truncate | F | fact_set_rr@multi_hop | exploratory | +0.011 | [-0.019, +0.045] | 95 |
| g-s0-r1.5-laya | truncate | C | fact_rr@factual | curve_point | -0.028 | [-0.038, -0.020] | 1176 |
| g-s0-r1.5-laya | truncate | C | fact_set_rr@multi_hop | curve_point | +0.185 | [+0.128, +0.242] | 95 |
| g-s0-r1.5-laya | truncate | F | fact_rr@factual | curve_point | -0.009 | [-0.019, +0.001] | 1176 |
| g-s0-r1.5-laya | truncate | F | fact_set_rr@multi_hop | curve_point | +0.134 | [+0.067, +0.203] | 95 |
| g-s0-r2-laya | truncate | C | fact_rr@factual | curve_point | -0.027 | [-0.035, -0.020] | 1176 |
| g-s0-r2-laya | truncate | C | fact_set_rr@multi_hop | curve_point | +0.106 | [+0.056, +0.159] | 95 |
| g-s0-r2-laya | truncate | F | fact_rr@factual | curve_point | -0.008 | [-0.018, +0.002] | 1176 |
| g-s0-r2-laya | truncate | F | fact_set_rr@multi_hop | curve_point | +0.063 | [+0.004, +0.125] | 95 |
| s-laya-s0-k02 | truncate | C | fact_rr@factual | exploratory | -0.014 | [-0.021, -0.008] | 1176 |
| s-laya-s0-k02 | truncate | C | fact_set_rr@multi_hop | exploratory | +0.042 | [+0.011, +0.083] | 95 |
| s-laya-s0-k02 | truncate | F | fact_rr@factual | exploratory | +0.148 | [+0.130, +0.168] | 1176 |
| s-laya-s0-k02 | truncate | F | fact_set_rr@multi_hop | exploratory | +0.025 | [-0.016, +0.072] | 95 |
| g-s0-own-laya | fill | C | fact_rr@factual | ablation | -0.020 | [-0.026, -0.014] | 1176 |
| g-s0-own-laya | fill | C | fact_set_rr@multi_hop | ablation | +0.070 | [+0.032, +0.110] | 95 |
| g-s0-own-laya | fill | F | fact_rr@factual | ablation | -0.000 | [-0.009, +0.009] | 1176 |
| g-s0-own-laya | fill | F | fact_set_rr@multi_hop | ablation | +0.025 | [-0.027, +0.080] | 95 |
| g-s0-own-laya | standard | C | fact_rr@factual | ablation | -0.020 | [-0.026, -0.014] | 1176 |
| g-s0-own-laya | standard | C | fact_set_rr@multi_hop | ablation | +0.071 | [+0.035, +0.111] | 95 |
| g-s0-own-laya | standard | F | fact_rr@factual | ablation | -0.000 | [-0.009, +0.009] | 1176 |
| g-s0-own-laya | standard | F | fact_set_rr@multi_hop | ablation | +0.031 | [-0.019, +0.084] | 95 |
| g-s0-r3-laya | truncate | C | fact_rr@factual | curve_point | -0.018 | [-0.024, -0.013] | 1176 |
| g-s0-r3-laya | truncate | C | fact_set_rr@multi_hop | curve_point | +0.050 | [+0.015, +0.090] | 95 |
| g-s0-r3-laya | truncate | F | fact_rr@factual | curve_point | +0.001 | [-0.007, +0.010] | 1176 |
| g-s0-r3-laya | truncate | F | fact_set_rr@multi_hop | curve_point | +0.019 | [-0.025, +0.067] | 95 |
| s-laya-s0-k03 | truncate | C | fact_rr@factual | exploratory | -0.021 | [-0.028, -0.014] | 1176 |
| s-laya-s0-k03 | truncate | C | fact_set_rr@multi_hop | exploratory | +0.064 | [+0.029, +0.104] | 95 |
| s-laya-s0-k03 | truncate | F | fact_rr@factual | exploratory | +0.035 | [+0.023, +0.047] | 1176 |
| s-laya-s0-k03 | truncate | F | fact_set_rr@multi_hop | exploratory | +0.032 | [-0.014, +0.082] | 95 |
| g-s0-r4-laya | truncate | C | fact_rr@factual | curve_point | -0.032 | [-0.041, -0.024] | 1176 |
| g-s0-r4-laya | truncate | C | fact_set_rr@multi_hop | curve_point | +0.008 | [-0.018, +0.035] | 95 |
| g-s0-r4-laya | truncate | F | fact_rr@factual | curve_point | -0.011 | [-0.022, +0.000] | 1176 |
| g-s0-r4-laya | truncate | F | fact_set_rr@multi_hop | curve_point | -0.013 | [-0.041, +0.015] | 95 |
| s-laya-s0-k08 | truncate | C | fact_rr@factual | exploratory | -0.020 | [-0.026, -0.014] | 1176 |
| s-laya-s0-k08 | truncate | C | fact_set_rr@multi_hop | exploratory | +0.078 | [+0.040, +0.118] | 95 |
| s-laya-s0-k08 | truncate | F | fact_rr@factual | exploratory | -0.000 | [-0.009, +0.009] | 1176 |
| s-laya-s0-k08 | truncate | F | fact_set_rr@multi_hop | exploratory | +0.026 | [-0.021, +0.076] | 95 |
| g-s0-r0.25-lexical | truncate | C | fact_rr@factual | curve_point | -0.175 | [-0.193, -0.158] | 1176 |
| g-s0-r0.25-lexical | truncate | C | fact_set_rr@multi_hop | curve_point | +0.103 | [+0.067, +0.140] | 95 |
| g-s0-r0.25-lexical | truncate | F | fact_rr@factual | curve_point | +0.244 | [+0.219, +0.268] | 1176 |
| g-s0-r0.25-lexical | truncate | F | fact_set_rr@multi_hop | curve_point | +0.074 | [+0.036, +0.116] | 95 |
| g-s0-r0.75-lexical | truncate | C | fact_rr@factual | curve_point | -0.285 | [-0.303, -0.266] | 1176 |
| g-s0-r0.75-lexical | truncate | C | fact_set_rr@multi_hop | curve_point | +0.120 | [+0.072, +0.170] | 95 |
| g-s0-r0.75-lexical | truncate | F | fact_rr@factual | curve_point | +0.136 | [+0.115, +0.157] | 1176 |
| g-s0-r0.75-lexical | truncate | F | fact_set_rr@multi_hop | curve_point | +0.091 | [+0.039, +0.147] | 95 |
| g-s0-r1-lexical | truncate | C | fact_rr@factual | curve_point | -0.249 | [-0.268, -0.231] | 1176 |
| g-s0-r1-lexical | truncate | C | fact_set_rr@multi_hop | curve_point | +0.072 | [+0.029, +0.116] | 95 |
| g-s0-r1-lexical | truncate | F | fact_rr@factual | curve_point | +0.176 | [+0.153, +0.198] | 1176 |
| g-s0-r1-lexical | truncate | F | fact_set_rr@multi_hop | curve_point | +0.042 | [+0.001, +0.086] | 95 |
| s-lexical-s0-k01 | truncate | C | fact_rr@factual | exploratory | +0.583 | [+0.550, +0.616] | 1176 |
| s-lexical-s0-k01 | truncate | C | fact_set_rr@multi_hop | exploratory | +0.000 | [+0.000, +0.000] | 95 |
| s-lexical-s0-k01 | truncate | F | fact_rr@factual | exploratory | +0.802 | [+0.776, +0.828] | 1176 |
| s-lexical-s0-k01 | truncate | F | fact_set_rr@multi_hop | exploratory | +0.000 | [+0.000, +0.000] | 95 |
| g-s0-r1.5-lexical | truncate | C | fact_rr@factual | curve_point | -0.155 | [-0.172, -0.139] | 1176 |
| g-s0-r1.5-lexical | truncate | C | fact_set_rr@multi_hop | curve_point | +0.029 | [+0.003, +0.058] | 95 |
| g-s0-r1.5-lexical | truncate | F | fact_rr@factual | curve_point | +0.290 | [+0.270, +0.310] | 1176 |
| g-s0-r1.5-lexical | truncate | F | fact_set_rr@multi_hop | curve_point | +0.004 | [-0.022, +0.030] | 95 |
| g-s0-r2-lexical | truncate | C | fact_rr@factual | curve_point | -0.115 | [-0.129, -0.101] | 1176 |
| g-s0-r2-lexical | truncate | C | fact_set_rr@multi_hop | curve_point | +0.018 | [-0.004, +0.042] | 95 |
| g-s0-r2-lexical | truncate | F | fact_rr@factual | curve_point | +0.362 | [+0.342, +0.381] | 1176 |
| g-s0-r2-lexical | truncate | F | fact_set_rr@multi_hop | curve_point | -0.009 | [-0.034, +0.014] | 95 |
| s-lexical-s0-k02 | truncate | C | fact_rr@factual | exploratory | -0.071 | [-0.087, -0.056] | 1176 |
| s-lexical-s0-k02 | truncate | C | fact_set_rr@multi_hop | exploratory | +0.011 | [+0.000, +0.026] | 95 |
| s-lexical-s0-k02 | truncate | F | fact_rr@factual | exploratory | +0.554 | [+0.531, +0.576] | 1176 |
| s-lexical-s0-k02 | truncate | F | fact_set_rr@multi_hop | exploratory | -0.005 | [-0.023, +0.012] | 95 |
| g-s0-own-lexical | fill | C | fact_rr@factual | ablation | -0.079 | [-0.093, -0.066] | 1176 |
| g-s0-own-lexical | fill | C | fact_set_rr@multi_hop | ablation | +0.024 | [+0.001, +0.048] | 95 |
| g-s0-own-lexical | fill | F | fact_rr@factual | ablation | +0.413 | [+0.393, +0.434] | 1176 |
| g-s0-own-lexical | fill | F | fact_set_rr@multi_hop | ablation | -0.004 | [-0.027, +0.020] | 95 |
| g-s0-own-lexical | standard | C | fact_rr@factual | ablation | -0.079 | [-0.093, -0.066] | 1176 |
| g-s0-own-lexical | standard | C | fact_set_rr@multi_hop | ablation | +0.024 | [+0.001, +0.048] | 95 |
| g-s0-own-lexical | standard | F | fact_rr@factual | ablation | +0.434 | [+0.413, +0.455] | 1176 |
| g-s0-own-lexical | standard | F | fact_set_rr@multi_hop | ablation | -0.001 | [-0.024, +0.021] | 95 |
| g-s0-r3-lexical | truncate | C | fact_rr@factual | curve_point | -0.038 | [-0.047, -0.029] | 1176 |
| g-s0-r3-lexical | truncate | C | fact_set_rr@multi_hop | curve_point | -0.005 | [-0.022, +0.010] | 95 |
| g-s0-r3-lexical | truncate | F | fact_rr@factual | curve_point | +0.471 | [+0.452, +0.490] | 1176 |
| g-s0-r3-lexical | truncate | F | fact_set_rr@multi_hop | curve_point | -0.012 | [-0.033, +0.009] | 95 |
| s-lexical-s0-k03 | truncate | C | fact_rr@factual | exploratory | -0.085 | [-0.099, -0.071] | 1176 |
| s-lexical-s0-k03 | truncate | C | fact_set_rr@multi_hop | exploratory | +0.016 | [-0.003, +0.036] | 95 |
| s-lexical-s0-k03 | truncate | F | fact_rr@factual | exploratory | +0.477 | [+0.455, +0.498] | 1176 |
| s-lexical-s0-k03 | truncate | F | fact_set_rr@multi_hop | exploratory | -0.005 | [-0.025, +0.014] | 95 |
| g-s0-r4-lexical | truncate | C | fact_rr@factual | curve_point | -0.045 | [-0.059, -0.032] | 1176 |
| g-s0-r4-lexical | truncate | C | fact_set_rr@multi_hop | curve_point | +0.002 | [-0.015, +0.018] | 95 |
| g-s0-r4-lexical | truncate | F | fact_rr@factual | curve_point | +0.465 | [+0.443, +0.486] | 1176 |
| g-s0-r4-lexical | truncate | F | fact_set_rr@multi_hop | curve_point | -0.020 | [-0.045, +0.004] | 95 |
| s-lexical-s0-k08 | truncate | C | fact_rr@factual | exploratory | -0.077 | [-0.091, -0.064] | 1176 |
| s-lexical-s0-k08 | truncate | C | fact_set_rr@multi_hop | exploratory | +0.025 | [-0.001, +0.052] | 95 |
| s-lexical-s0-k08 | truncate | F | fact_rr@factual | exploratory | +0.355 | [+0.337, +0.372] | 1176 |
| s-lexical-s0-k08 | truncate | F | fact_set_rr@multi_hop | exploratory | -0.002 | [-0.022, +0.019] | 95 |
| g-s1-r0.25-laya | truncate | C | fact_rr@factual | descriptive | -0.024 | [-0.030, -0.018] | 1176 |
| g-s1-r0.25-laya | truncate | C | fact_set_rr@multi_hop | descriptive | +0.370 | [+0.313, +0.431] | 95 |
| g-s1-r0.25-laya | truncate | F | fact_rr@factual | descriptive | -0.004 | [-0.013, +0.004] | 1176 |
| g-s1-r0.25-laya | truncate | F | fact_set_rr@multi_hop | descriptive | +0.323 | [+0.257, +0.389] | 95 |
| g-s1-r0.75-laya | truncate | C | fact_rr@factual | descriptive | -0.011 | [-0.015, -0.008] | 1176 |
| g-s1-r0.75-laya | truncate | C | fact_set_rr@multi_hop | descriptive | +0.254 | [+0.191, +0.320] | 95 |
| g-s1-r0.75-laya | truncate | F | fact_rr@factual | descriptive | +0.008 | [+0.002, +0.015] | 1176 |
| g-s1-r0.75-laya | truncate | F | fact_set_rr@multi_hop | descriptive | +0.203 | [+0.131, +0.277] | 95 |
| g-s1-own-laya | fill | C | fact_rr@factual | descriptive | +0.000 | [+0.000, +0.000] | 1176 |
| g-s1-own-laya | fill | C | fact_set_rr@multi_hop | descriptive | +0.129 | [+0.083, +0.175] | 95 |
| g-s1-own-laya | fill | F | fact_rr@factual | descriptive | +0.019 | [+0.014, +0.025] | 1176 |
| g-s1-own-laya | fill | F | fact_set_rr@multi_hop | descriptive | +0.079 | [+0.033, +0.126] | 95 |
| g-s1-own-laya | standard | C | fact_rr@factual | descriptive | +0.000 | [+0.000, +0.000] | 1176 |
| g-s1-own-laya | standard | C | fact_set_rr@multi_hop | descriptive | +0.129 | [+0.084, +0.176] | 95 |
| g-s1-own-laya | standard | F | fact_rr@factual | descriptive | +0.019 | [+0.014, +0.025] | 1176 |
| g-s1-own-laya | standard | F | fact_set_rr@multi_hop | descriptive | +0.080 | [+0.034, +0.127] | 95 |
| g-s1-own-laya | truncate | C | fact_rr@factual | descriptive | +0.000 | [+0.000, +0.000] | 1176 |
| g-s1-own-laya | truncate | C | fact_set_rr@multi_hop | descriptive | +0.129 | [+0.084, +0.176] | 95 |
| g-s1-own-laya | truncate | F | fact_rr@factual | descriptive | +0.019 | [+0.014, +0.025] | 1176 |
| g-s1-own-laya | truncate | F | fact_set_rr@multi_hop | descriptive | +0.078 | [+0.032, +0.125] | 95 |
| g-s1-r1-laya | truncate | C | fact_rr@factual | descriptive | +0.000 | [+0.000, +0.000] | 1176 |
| g-s1-r1-laya | truncate | C | fact_set_rr@multi_hop | descriptive | +0.129 | [+0.084, +0.176] | 95 |
| g-s1-r1-laya | truncate | F | fact_rr@factual | descriptive | +0.019 | [+0.014, +0.025] | 1176 |
| g-s1-r1-laya | truncate | F | fact_set_rr@multi_hop | descriptive | +0.078 | [+0.032, +0.125] | 95 |
| g-s1-r1.5-laya | truncate | C | fact_rr@factual | descriptive | -0.014 | [-0.018, -0.009] | 1176 |
| g-s1-r1.5-laya | truncate | C | fact_set_rr@multi_hop | descriptive | +0.050 | [+0.024, +0.080] | 95 |
| g-s1-r1.5-laya | truncate | F | fact_rr@factual | descriptive | +0.006 | [-0.002, +0.014] | 1176 |
| g-s1-r1.5-laya | truncate | F | fact_set_rr@multi_hop | descriptive | +0.003 | [-0.023, +0.030] | 95 |
| g-s1-r2-laya | truncate | C | fact_rr@factual | descriptive | -0.022 | [-0.027, -0.017] | 1176 |
| g-s1-r2-laya | truncate | C | fact_set_rr@multi_hop | descriptive | +0.032 | [+0.009, +0.056] | 95 |
| g-s1-r2-laya | truncate | F | fact_rr@factual | descriptive | -0.003 | [-0.011, +0.005] | 1176 |
| g-s1-r2-laya | truncate | F | fact_set_rr@multi_hop | descriptive | -0.009 | [-0.033, +0.013] | 95 |
| g-s1-r3-laya | truncate | C | fact_rr@factual | descriptive | -0.015 | [-0.020, -0.010] | 1176 |
| g-s1-r3-laya | truncate | C | fact_set_rr@multi_hop | descriptive | +0.016 | [-0.004, +0.038] | 95 |
| g-s1-r3-laya | truncate | F | fact_rr@factual | descriptive | +0.005 | [-0.004, +0.013] | 1176 |
| g-s1-r3-laya | truncate | F | fact_set_rr@multi_hop | descriptive | -0.015 | [-0.040, +0.009] | 95 |
| g-s1-r4-laya | truncate | C | fact_rr@factual | descriptive | -0.033 | [-0.041, -0.026] | 1176 |
| g-s1-r4-laya | truncate | C | fact_set_rr@multi_hop | descriptive | +0.013 | [-0.005, +0.032] | 95 |
| g-s1-r4-laya | truncate | F | fact_rr@factual | descriptive | -0.014 | [-0.024, -0.004] | 1176 |
| g-s1-r4-laya | truncate | F | fact_set_rr@multi_hop | descriptive | -0.004 | [-0.032, +0.023] | 95 |
| g-s1-r0.25-lexical | truncate | C | fact_rr@factual | descriptive | -0.161 | [-0.178, -0.145] | 1176 |
| g-s1-r0.25-lexical | truncate | C | fact_set_rr@multi_hop | descriptive | +0.112 | [+0.061, +0.167] | 95 |
| g-s1-r0.25-lexical | truncate | F | fact_rr@factual | descriptive | +0.255 | [+0.231, +0.278] | 1176 |
| g-s1-r0.25-lexical | truncate | F | fact_set_rr@multi_hop | descriptive | +0.081 | [+0.038, +0.129] | 95 |
| g-s1-r0.75-lexical | truncate | C | fact_rr@factual | descriptive | -0.221 | [-0.234, -0.207] | 1176 |
| g-s1-r0.75-lexical | truncate | C | fact_set_rr@multi_hop | descriptive | +0.103 | [+0.049, +0.163] | 95 |
| g-s1-r0.75-lexical | truncate | F | fact_rr@factual | descriptive | +0.195 | [+0.177, +0.214] | 1176 |
| g-s1-r0.75-lexical | truncate | F | fact_set_rr@multi_hop | descriptive | +0.069 | [+0.024, +0.123] | 95 |
| g-s1-own-lexical | fill | C | fact_rr@factual | descriptive | -0.255 | [-0.268, -0.242] | 1176 |
| g-s1-own-lexical | fill | C | fact_set_rr@multi_hop | descriptive | +0.068 | [+0.033, +0.103] | 95 |
| g-s1-own-lexical | fill | F | fact_rr@factual | descriptive | +0.161 | [+0.145, +0.177] | 1176 |
| g-s1-own-lexical | fill | F | fact_set_rr@multi_hop | descriptive | +0.037 | [+0.018, +0.057] | 95 |
| g-s1-own-lexical | standard | C | fact_rr@factual | descriptive | -0.255 | [-0.268, -0.242] | 1176 |
| g-s1-own-lexical | standard | C | fact_set_rr@multi_hop | descriptive | +0.069 | [+0.034, +0.105] | 95 |
| g-s1-own-lexical | standard | F | fact_rr@factual | descriptive | +0.161 | [+0.145, +0.177] | 1176 |
| g-s1-own-lexical | standard | F | fact_set_rr@multi_hop | descriptive | +0.037 | [+0.018, +0.057] | 95 |
| g-s1-own-lexical | truncate | C | fact_rr@factual | descriptive | -0.255 | [-0.268, -0.242] | 1176 |
| g-s1-own-lexical | truncate | C | fact_set_rr@multi_hop | descriptive | +0.069 | [+0.034, +0.105] | 95 |
| g-s1-own-lexical | truncate | F | fact_rr@factual | descriptive | +0.161 | [+0.145, +0.177] | 1176 |
| g-s1-own-lexical | truncate | F | fact_set_rr@multi_hop | descriptive | +0.036 | [+0.017, +0.056] | 95 |
| g-s1-r1-lexical | truncate | C | fact_rr@factual | descriptive | -0.256 | [-0.269, -0.242] | 1176 |
| g-s1-r1-lexical | truncate | C | fact_set_rr@multi_hop | descriptive | +0.069 | [+0.034, +0.105] | 95 |
| g-s1-r1-lexical | truncate | F | fact_rr@factual | descriptive | +0.162 | [+0.146, +0.178] | 1176 |
| g-s1-r1-lexical | truncate | F | fact_set_rr@multi_hop | descriptive | +0.036 | [+0.017, +0.056] | 95 |
| g-s1-r1.5-lexical | truncate | C | fact_rr@factual | descriptive | -0.380 | [-0.399, -0.360] | 1176 |
| g-s1-r1.5-lexical | truncate | C | fact_set_rr@multi_hop | descriptive | +0.041 | [+0.012, +0.071] | 95 |
| g-s1-r1.5-lexical | truncate | F | fact_rr@factual | descriptive | +0.054 | [+0.035, +0.072] | 1176 |
| g-s1-r1.5-lexical | truncate | F | fact_set_rr@multi_hop | descriptive | +0.009 | [-0.010, +0.028] | 95 |
| g-s1-r2-lexical | truncate | C | fact_rr@factual | descriptive | -0.354 | [-0.371, -0.336] | 1176 |
| g-s1-r2-lexical | truncate | C | fact_set_rr@multi_hop | descriptive | +0.023 | [+0.001, +0.046] | 95 |
| g-s1-r2-lexical | truncate | F | fact_rr@factual | descriptive | +0.098 | [+0.080, +0.117] | 1176 |
| g-s1-r2-lexical | truncate | F | fact_set_rr@multi_hop | descriptive | -0.004 | [-0.023, +0.017] | 95 |
| g-s1-r3-lexical | truncate | C | fact_rr@factual | descriptive | -0.282 | [-0.301, -0.262] | 1176 |
| g-s1-r3-lexical | truncate | C | fact_set_rr@multi_hop | descriptive | +0.003 | [-0.011, +0.019] | 95 |
| g-s1-r3-lexical | truncate | F | fact_rr@factual | descriptive | +0.195 | [+0.168, +0.221] | 1176 |
| g-s1-r3-lexical | truncate | F | fact_set_rr@multi_hop | descriptive | -0.015 | [-0.040, +0.013] | 95 |
| g-s1-r4-lexical | truncate | C | fact_rr@factual | descriptive | -0.183 | [-0.201, -0.165] | 1176 |
| g-s1-r4-lexical | truncate | C | fact_set_rr@multi_hop | descriptive | +0.004 | [-0.015, +0.023] | 95 |
| g-s1-r4-lexical | truncate | F | fact_rr@factual | descriptive | +0.332 | [+0.302, +0.362] | 1176 |
| g-s1-r4-lexical | truncate | F | fact_set_rr@multi_hop | descriptive | +0.006 | [-0.012, +0.025] | 95 |
| g-s2-r0.5-laya | truncate | C | fact_rr@factual | curve_point | -0.033 | [-0.039, -0.027] | 1176 |
| g-s2-r0.5-laya | truncate | C | fact_set_rr@multi_hop | curve_point | +0.326 | [+0.272, +0.377] | 95 |
| g-s2-r0.5-laya | truncate | F | fact_rr@factual | curve_point | -0.013 | [-0.022, -0.005] | 1176 |
| g-s2-r0.5-laya | truncate | F | fact_set_rr@multi_hop | curve_point | +0.274 | [+0.210, +0.338] | 95 |
| g-s2-r0.75-laya | truncate | C | fact_rr@factual | curve_point | -0.029 | [-0.037, -0.021] | 1176 |
| g-s2-r0.75-laya | truncate | C | fact_set_rr@multi_hop | curve_point | +0.290 | [+0.222, +0.369] | 95 |
| g-s2-r0.75-laya | truncate | F | fact_rr@factual | curve_point | -0.010 | [-0.019, -0.001] | 1176 |
| g-s2-r0.75-laya | truncate | F | fact_set_rr@multi_hop | curve_point | +0.239 | [+0.159, +0.329] | 95 |
| g-s2-r1-laya | truncate | C | fact_rr@factual | curve_point | -0.025 | [-0.031, -0.019] | 1176 |
| g-s2-r1-laya | truncate | C | fact_set_rr@multi_hop | curve_point | +0.252 | [+0.199, +0.309] | 95 |
| g-s2-r1-laya | truncate | F | fact_rr@factual | curve_point | -0.005 | [-0.014, +0.003] | 1176 |
| g-s2-r1-laya | truncate | F | fact_set_rr@multi_hop | curve_point | +0.201 | [+0.134, +0.270] | 95 |
| g-s2-r1.5-laya | truncate | C | fact_rr@factual | curve_point | -0.024 | [-0.029, -0.019] | 1176 |
| g-s2-r1.5-laya | truncate | C | fact_set_rr@multi_hop | curve_point | +0.204 | [+0.157, +0.253] | 95 |
| g-s2-r1.5-laya | truncate | F | fact_rr@factual | curve_point | -0.004 | [-0.013, +0.004] | 1176 |
| g-s2-r1.5-laya | truncate | F | fact_set_rr@multi_hop | curve_point | +0.156 | [+0.101, +0.213] | 95 |
| g-s2-r2-laya | truncate | C | fact_rr@factual | curve_point | -0.036 | [-0.043, -0.029] | 1176 |
| g-s2-r2-laya | truncate | C | fact_set_rr@multi_hop | curve_point | +0.121 | [+0.072, +0.172] | 95 |
| g-s2-r2-laya | truncate | F | fact_rr@factual | curve_point | -0.016 | [-0.026, -0.007] | 1176 |
| g-s2-r2-laya | truncate | F | fact_set_rr@multi_hop | curve_point | +0.074 | [+0.021, +0.129] | 95 |
| g-s2-own-laya | fill | C | fact_rr@factual | ablation | -0.020 | [-0.027, -0.014] | 1176 |
| g-s2-own-laya | fill | C | fact_set_rr@multi_hop | ablation | +0.077 | [+0.038, +0.118] | 95 |
| g-s2-own-laya | fill | F | fact_rr@factual | ablation | -0.001 | [-0.010, +0.008] | 1176 |
| g-s2-own-laya | fill | F | fact_set_rr@multi_hop | ablation | +0.027 | [-0.017, +0.071] | 95 |
| g-s2-own-laya | standard | C | fact_rr@factual | ablation | -0.020 | [-0.027, -0.014] | 1176 |
| g-s2-own-laya | standard | C | fact_set_rr@multi_hop | ablation | +0.078 | [+0.040, +0.119] | 95 |
| g-s2-own-laya | standard | F | fact_rr@factual | ablation | +0.009 | [+0.001, +0.017] | 1176 |
| g-s2-own-laya | standard | F | fact_set_rr@multi_hop | ablation | +0.032 | [-0.011, +0.076] | 95 |
| g-s2-r3-laya | truncate | C | fact_rr@factual | curve_point | -0.024 | [-0.030, -0.018] | 1176 |
| g-s2-r3-laya | truncate | C | fact_set_rr@multi_hop | curve_point | +0.019 | [-0.004, +0.045] | 95 |
| g-s2-r3-laya | truncate | F | fact_rr@factual | curve_point | -0.004 | [-0.014, +0.005] | 1176 |
| g-s2-r3-laya | truncate | F | fact_set_rr@multi_hop | curve_point | -0.018 | [-0.050, +0.013] | 95 |
| g-s2-r4-laya | truncate | C | fact_rr@factual | curve_point | -0.019 | [-0.025, -0.014] | 1176 |
| g-s2-r4-laya | truncate | C | fact_set_rr@multi_hop | curve_point | -0.004 | [-0.022, +0.013] | 95 |
| g-s2-r4-laya | truncate | F | fact_rr@factual | curve_point | +0.000 | [-0.009, +0.009] | 1176 |
| g-s2-r4-laya | truncate | F | fact_set_rr@multi_hop | curve_point | -0.026 | [-0.051, -0.004] | 95 |
| g-s2-r0.5-lexical | truncate | C | fact_rr@factual | curve_point | -0.213 | [-0.232, -0.194] | 1176 |
| g-s2-r0.5-lexical | truncate | C | fact_set_rr@multi_hop | curve_point | +0.127 | [+0.082, +0.176] | 95 |
| g-s2-r0.5-lexical | truncate | F | fact_rr@factual | curve_point | +0.211 | [+0.189, +0.231] | 1176 |
| g-s2-r0.5-lexical | truncate | F | fact_set_rr@multi_hop | curve_point | +0.095 | [+0.051, +0.144] | 95 |
| g-s2-r0.75-lexical | truncate | C | fact_rr@factual | curve_point | -0.185 | [-0.201, -0.169] | 1176 |
| g-s2-r0.75-lexical | truncate | C | fact_set_rr@multi_hop | curve_point | +0.113 | [+0.074, +0.153] | 95 |
| g-s2-r0.75-lexical | truncate | F | fact_rr@factual | curve_point | +0.240 | [+0.221, +0.260] | 1176 |
| g-s2-r0.75-lexical | truncate | F | fact_set_rr@multi_hop | curve_point | +0.085 | [+0.049, +0.122] | 95 |
| g-s2-r1-lexical | truncate | C | fact_rr@factual | curve_point | -0.164 | [-0.179, -0.150] | 1176 |
| g-s2-r1-lexical | truncate | C | fact_set_rr@multi_hop | curve_point | +0.075 | [+0.038, +0.116] | 95 |
| g-s2-r1-lexical | truncate | F | fact_rr@factual | curve_point | +0.264 | [+0.245, +0.283] | 1176 |
| g-s2-r1-lexical | truncate | F | fact_set_rr@multi_hop | curve_point | +0.049 | [+0.005, +0.099] | 95 |
| g-s2-r1.5-lexical | truncate | C | fact_rr@factual | curve_point | -0.165 | [-0.180, -0.150] | 1176 |
| g-s2-r1.5-lexical | truncate | C | fact_set_rr@multi_hop | curve_point | +0.063 | [+0.029, +0.100] | 95 |
| g-s2-r1.5-lexical | truncate | F | fact_rr@factual | curve_point | +0.272 | [+0.251, +0.292] | 1176 |
| g-s2-r1.5-lexical | truncate | F | fact_set_rr@multi_hop | curve_point | +0.038 | [-0.000, +0.080] | 95 |
| g-s2-r2-lexical | truncate | C | fact_rr@factual | curve_point | -0.182 | [-0.197, -0.167] | 1176 |
| g-s2-r2-lexical | truncate | C | fact_set_rr@multi_hop | curve_point | +0.035 | [+0.009, +0.062] | 95 |
| g-s2-r2-lexical | truncate | F | fact_rr@factual | curve_point | +0.271 | [+0.250, +0.293] | 1176 |
| g-s2-r2-lexical | truncate | F | fact_set_rr@multi_hop | curve_point | +0.008 | [-0.023, +0.042] | 95 |
| g-s2-own-lexical | fill | C | fact_rr@factual | ablation | -0.150 | [-0.166, -0.134] | 1176 |
| g-s2-own-lexical | fill | C | fact_set_rr@multi_hop | ablation | +0.012 | [-0.011, +0.038] | 95 |
| g-s2-own-lexical | fill | F | fact_rr@factual | ablation | +0.323 | [+0.301, +0.346] | 1176 |
| g-s2-own-lexical | fill | F | fact_set_rr@multi_hop | ablation | -0.000 | [-0.030, +0.032] | 95 |
| g-s2-own-lexical | standard | C | fact_rr@factual | ablation | -0.150 | [-0.166, -0.134] | 1176 |
| g-s2-own-lexical | standard | C | fact_set_rr@multi_hop | ablation | +0.016 | [-0.006, +0.041] | 95 |
| g-s2-own-lexical | standard | F | fact_rr@factual | ablation | +0.331 | [+0.309, +0.353] | 1176 |
| g-s2-own-lexical | standard | F | fact_set_rr@multi_hop | ablation | -0.000 | [-0.030, +0.032] | 95 |
| g-s2-r3-lexical | truncate | C | fact_rr@factual | curve_point | -0.072 | [-0.084, -0.060] | 1176 |
| g-s2-r3-lexical | truncate | C | fact_set_rr@multi_hop | curve_point | +0.009 | [-0.014, +0.035] | 95 |
| g-s2-r3-lexical | truncate | F | fact_rr@factual | curve_point | +0.413 | [+0.392, +0.433] | 1176 |
| g-s2-r3-lexical | truncate | F | fact_set_rr@multi_hop | curve_point | -0.005 | [-0.032, +0.025] | 95 |
| g-s2-r4-lexical | truncate | C | fact_rr@factual | curve_point | -0.014 | [-0.020, -0.009] | 1176 |
| g-s2-r4-lexical | truncate | C | fact_set_rr@multi_hop | curve_point | +0.006 | [-0.014, +0.026] | 95 |
| g-s2-r4-lexical | truncate | F | fact_rr@factual | curve_point | +0.481 | [+0.463, +0.500] | 1176 |
| g-s2-r4-lexical | truncate | F | fact_set_rr@multi_hop | curve_point | -0.010 | [-0.030, +0.011] | 95 |
