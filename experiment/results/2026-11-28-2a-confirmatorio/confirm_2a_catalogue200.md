# Análise confirmatória da fase 2a

Corpora: c2a_200 (200 documentos). Regra confirmatória: `truncate`. Semente 20260915; 50000 reamostras nas células confirmatórias, 10000 no resto. Bootstrap por documento estratificado por corpus. δ = 0.05.

- Aviso: family contained_rr@factual has no confirmatory cell: nothing is tested in it
- Aviso: family fact_rr@factual has no confirmatory cell: nothing is tested in it
- Aviso: family fact_set_rr@multi_hop has no confirmatory cell: nothing is tested in it

## Discordâncias entre `fact_rr` e `contained_rr` (35 de 48 células com sinal ou leitura diferentes)

Por braço, perguntas factuais em que as duas métricas creditam posições diferentes: (a) `fact_rr` > `contained_rr`, fato achado fora da página esperada; (b) `contained_rr` > `fact_rr`, página esperada sem a frase.


## Curvas confirmatórias (0; Holm sobre elas)


## Descritivas, ablação e exploratórias (intervalo, sem teste; `fact_rr` factuais e `fact_set_rr`; 96 de 240 linhas)

| célula | regra | B − | métrica | estatuto | Δ | IC 95% | perguntas |
|---|---|---|---|---|---|---|---|
| g-oracle-laya | fill | C | fact_rr@factual | ablation | +0.000 | [+0.000, +0.000] | 1177 |
| g-oracle-laya | fill | C | fact_set_rr@multi_hop | ablation | +0.046 | [+0.014, +0.082] | 92 |
| g-oracle-laya | fill | F | fact_rr@factual | ablation | +0.047 | [+0.038, +0.057] | 1177 |
| g-oracle-laya | fill | F | fact_set_rr@multi_hop | ablation | +0.008 | [-0.013, +0.030] | 92 |
| g-oracle-laya | standard | C | fact_rr@factual | ablation | +0.000 | [+0.000, +0.000] | 1177 |
| g-oracle-laya | standard | C | fact_set_rr@multi_hop | ablation | +0.046 | [+0.014, +0.082] | 92 |
| g-oracle-laya | standard | F | fact_rr@factual | ablation | +0.047 | [+0.038, +0.057] | 1177 |
| g-oracle-laya | standard | F | fact_set_rr@multi_hop | ablation | +0.008 | [-0.013, +0.030] | 92 |
| g-oracle-laya | truncate | C | fact_rr@factual | ablation | +0.000 | [+0.000, +0.000] | 1177 |
| g-oracle-laya | truncate | C | fact_set_rr@multi_hop | ablation | +0.046 | [+0.014, +0.082] | 92 |
| g-oracle-laya | truncate | F | fact_rr@factual | ablation | +0.047 | [+0.038, +0.057] | 1177 |
| g-oracle-laya | truncate | F | fact_set_rr@multi_hop | ablation | +0.008 | [-0.013, +0.030] | 92 |
| g-oracle-lexical | fill | C | fact_rr@factual | ablation | -0.350 | [-0.362, -0.339] | 1177 |
| g-oracle-lexical | fill | C | fact_set_rr@multi_hop | ablation | +0.006 | [-0.014, +0.024] | 92 |
| g-oracle-lexical | fill | F | fact_rr@factual | ablation | +0.075 | [+0.068, +0.081] | 1177 |
| g-oracle-lexical | fill | F | fact_set_rr@multi_hop | ablation | -0.020 | [-0.046, +0.003] | 92 |
| g-oracle-lexical | standard | C | fact_rr@factual | ablation | -0.350 | [-0.362, -0.339] | 1177 |
| g-oracle-lexical | standard | C | fact_set_rr@multi_hop | ablation | +0.006 | [-0.014, +0.024] | 92 |
| g-oracle-lexical | standard | F | fact_rr@factual | ablation | +0.075 | [+0.068, +0.081] | 1177 |
| g-oracle-lexical | standard | F | fact_set_rr@multi_hop | ablation | -0.020 | [-0.046, +0.003] | 92 |
| g-oracle-lexical | truncate | C | fact_rr@factual | ablation | -0.350 | [-0.362, -0.339] | 1177 |
| g-oracle-lexical | truncate | C | fact_set_rr@multi_hop | ablation | +0.006 | [-0.014, +0.024] | 92 |
| g-oracle-lexical | truncate | F | fact_rr@factual | ablation | +0.075 | [+0.068, +0.081] | 1177 |
| g-oracle-lexical | truncate | F | fact_set_rr@multi_hop | ablation | -0.022 | [-0.046, +0.000] | 92 |
| g-s0-own-laya | fill | C | fact_rr@factual | ablation | -0.036 | [-0.043, -0.028] | 1177 |
| g-s0-own-laya | fill | C | fact_set_rr@multi_hop | ablation | +0.020 | [-0.011, +0.052] | 92 |
| g-s0-own-laya | fill | F | fact_rr@factual | ablation | +0.017 | [+0.003, +0.032] | 1177 |
| g-s0-own-laya | fill | F | fact_set_rr@multi_hop | ablation | -0.002 | [-0.038, +0.035] | 92 |
| g-s0-own-laya | standard | C | fact_rr@factual | ablation | -0.036 | [-0.043, -0.028] | 1177 |
| g-s0-own-laya | standard | C | fact_set_rr@multi_hop | ablation | +0.020 | [-0.011, +0.052] | 92 |
| g-s0-own-laya | standard | F | fact_rr@factual | ablation | +0.017 | [+0.003, +0.032] | 1177 |
| g-s0-own-laya | standard | F | fact_set_rr@multi_hop | ablation | -0.000 | [-0.036, +0.037] | 92 |
| g-s0-own-laya | truncate | C | fact_rr@factual | ablation | -0.036 | [-0.043, -0.028] | 1177 |
| g-s0-own-laya | truncate | C | fact_set_rr@multi_hop | ablation | +0.020 | [-0.011, +0.052] | 92 |
| g-s0-own-laya | truncate | F | fact_rr@factual | ablation | +0.017 | [+0.003, +0.032] | 1177 |
| g-s0-own-laya | truncate | F | fact_set_rr@multi_hop | ablation | -0.005 | [-0.042, +0.033] | 92 |
| g-s0-own-lexical | fill | C | fact_rr@factual | ablation | +0.000 | [+0.000, +0.000] | 1177 |
| g-s0-own-lexical | fill | C | fact_set_rr@multi_hop | ablation | -0.008 | [-0.031, +0.010] | 92 |
| g-s0-own-lexical | fill | F | fact_rr@factual | ablation | +0.484 | [+0.469, +0.499] | 1177 |
| g-s0-own-lexical | fill | F | fact_set_rr@multi_hop | ablation | -0.021 | [-0.046, +0.002] | 92 |
| g-s0-own-lexical | standard | C | fact_rr@factual | ablation | +0.000 | [+0.000, +0.000] | 1177 |
| g-s0-own-lexical | standard | C | fact_set_rr@multi_hop | ablation | -0.008 | [-0.031, +0.010] | 92 |
| g-s0-own-lexical | standard | F | fact_rr@factual | ablation | +0.504 | [+0.489, +0.518] | 1177 |
| g-s0-own-lexical | standard | F | fact_set_rr@multi_hop | ablation | -0.021 | [-0.046, +0.002] | 92 |
| g-s0-own-lexical | truncate | C | fact_rr@factual | ablation | +0.000 | [+0.000, +0.000] | 1177 |
| g-s0-own-lexical | truncate | C | fact_set_rr@multi_hop | ablation | -0.008 | [-0.031, +0.010] | 92 |
| g-s0-own-lexical | truncate | F | fact_rr@factual | ablation | +0.504 | [+0.489, +0.518] | 1177 |
| g-s0-own-lexical | truncate | F | fact_set_rr@multi_hop | ablation | -0.021 | [-0.046, +0.002] | 92 |
| g-s1-own-laya | fill | C | fact_rr@factual | descriptive | +0.000 | [+0.000, +0.000] | 1177 |
| g-s1-own-laya | fill | C | fact_set_rr@multi_hop | descriptive | +0.074 | [+0.036, +0.115] | 92 |
| g-s1-own-laya | fill | F | fact_rr@factual | descriptive | +0.047 | [+0.038, +0.057] | 1177 |
| g-s1-own-laya | fill | F | fact_set_rr@multi_hop | descriptive | +0.039 | [+0.013, +0.066] | 92 |
| g-s1-own-laya | standard | C | fact_rr@factual | descriptive | +0.000 | [+0.000, +0.000] | 1177 |
| g-s1-own-laya | standard | C | fact_set_rr@multi_hop | descriptive | +0.074 | [+0.036, +0.115] | 92 |
| g-s1-own-laya | standard | F | fact_rr@factual | descriptive | +0.047 | [+0.038, +0.057] | 1177 |
| g-s1-own-laya | standard | F | fact_set_rr@multi_hop | descriptive | +0.039 | [+0.013, +0.066] | 92 |
| g-s1-own-laya | truncate | C | fact_rr@factual | descriptive | +0.000 | [+0.000, +0.000] | 1177 |
| g-s1-own-laya | truncate | C | fact_set_rr@multi_hop | descriptive | +0.074 | [+0.036, +0.115] | 92 |
| g-s1-own-laya | truncate | F | fact_rr@factual | descriptive | +0.047 | [+0.038, +0.057] | 1177 |
| g-s1-own-laya | truncate | F | fact_set_rr@multi_hop | descriptive | +0.039 | [+0.013, +0.066] | 92 |
| g-s1-own-lexical | fill | C | fact_rr@factual | descriptive | -0.350 | [-0.362, -0.339] | 1177 |
| g-s1-own-lexical | fill | C | fact_set_rr@multi_hop | descriptive | +0.040 | [+0.010, +0.069] | 92 |
| g-s1-own-lexical | fill | F | fact_rr@factual | descriptive | +0.075 | [+0.068, +0.081] | 1177 |
| g-s1-own-lexical | fill | F | fact_set_rr@multi_hop | descriptive | +0.014 | [+0.001, +0.028] | 92 |
| g-s1-own-lexical | standard | C | fact_rr@factual | descriptive | -0.350 | [-0.362, -0.339] | 1177 |
| g-s1-own-lexical | standard | C | fact_set_rr@multi_hop | descriptive | +0.040 | [+0.010, +0.069] | 92 |
| g-s1-own-lexical | standard | F | fact_rr@factual | descriptive | +0.075 | [+0.068, +0.081] | 1177 |
| g-s1-own-lexical | standard | F | fact_set_rr@multi_hop | descriptive | +0.014 | [+0.001, +0.028] | 92 |
| g-s1-own-lexical | truncate | C | fact_rr@factual | descriptive | -0.350 | [-0.362, -0.339] | 1177 |
| g-s1-own-lexical | truncate | C | fact_set_rr@multi_hop | descriptive | +0.040 | [+0.010, +0.069] | 92 |
| g-s1-own-lexical | truncate | F | fact_rr@factual | descriptive | +0.075 | [+0.068, +0.081] | 1177 |
| g-s1-own-lexical | truncate | F | fact_set_rr@multi_hop | descriptive | +0.012 | [-0.000, +0.026] | 92 |
| g-s2-own-laya | fill | C | fact_rr@factual | ablation | -0.038 | [-0.046, -0.030] | 1177 |
| g-s2-own-laya | fill | C | fact_set_rr@multi_hop | ablation | +0.047 | [+0.008, +0.085] | 92 |
| g-s2-own-laya | fill | F | fact_rr@factual | ablation | +0.055 | [+0.044, +0.067] | 1177 |
| g-s2-own-laya | fill | F | fact_set_rr@multi_hop | ablation | +0.021 | [-0.016, +0.057] | 92 |
| g-s2-own-laya | standard | C | fact_rr@factual | ablation | -0.038 | [-0.046, -0.030] | 1177 |
| g-s2-own-laya | standard | C | fact_set_rr@multi_hop | ablation | +0.047 | [+0.008, +0.085] | 92 |
| g-s2-own-laya | standard | F | fact_rr@factual | ablation | +0.055 | [+0.044, +0.067] | 1177 |
| g-s2-own-laya | standard | F | fact_set_rr@multi_hop | ablation | +0.022 | [-0.013, +0.058] | 92 |
| g-s2-own-laya | truncate | C | fact_rr@factual | ablation | -0.038 | [-0.046, -0.030] | 1177 |
| g-s2-own-laya | truncate | C | fact_set_rr@multi_hop | ablation | +0.047 | [+0.008, +0.085] | 92 |
| g-s2-own-laya | truncate | F | fact_rr@factual | ablation | +0.009 | [-0.004, +0.024] | 1177 |
| g-s2-own-laya | truncate | F | fact_set_rr@multi_hop | ablation | +0.022 | [-0.013, +0.058] | 92 |
| g-s2-own-lexical | fill | C | fact_rr@factual | ablation | -0.068 | [-0.081, -0.056] | 1177 |
| g-s2-own-lexical | fill | C | fact_set_rr@multi_hop | ablation | -0.000 | [-0.026, +0.021] | 92 |
| g-s2-own-lexical | fill | F | fact_rr@factual | ablation | +0.413 | [+0.397, +0.429] | 1177 |
| g-s2-own-lexical | fill | F | fact_set_rr@multi_hop | ablation | +0.013 | [+0.000, +0.028] | 92 |
| g-s2-own-lexical | standard | C | fact_rr@factual | ablation | -0.068 | [-0.081, -0.056] | 1177 |
| g-s2-own-lexical | standard | C | fact_set_rr@multi_hop | ablation | -0.000 | [-0.026, +0.021] | 92 |
| g-s2-own-lexical | standard | F | fact_rr@factual | ablation | +0.443 | [+0.427, +0.459] | 1177 |
| g-s2-own-lexical | standard | F | fact_set_rr@multi_hop | ablation | +0.013 | [+0.000, +0.028] | 92 |
| g-s2-own-lexical | truncate | C | fact_rr@factual | ablation | -0.068 | [-0.081, -0.056] | 1177 |
| g-s2-own-lexical | truncate | C | fact_set_rr@multi_hop | ablation | -0.000 | [-0.026, +0.021] | 92 |
| g-s2-own-lexical | truncate | F | fact_rr@factual | ablation | +0.430 | [+0.415, +0.445] | 1177 |
| g-s2-own-lexical | truncate | F | fact_set_rr@multi_hop | ablation | +0.011 | [-0.003, +0.026] | 92 |
