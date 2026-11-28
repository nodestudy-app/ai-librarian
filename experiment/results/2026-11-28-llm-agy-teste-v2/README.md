# Teste agy + codex v2, 2026-11-28 (5 documentos por língua, banco de fatos v2, verificador por frase)

Código: árvore de trabalho do branch `claude/ai-librarian-fase-2-orquestration-9e85f8`, sem commit (verificador por frase e reparo em `ai_librarian/experiment/llm_writer.py`, `--bank` e `--facts-per-page` em `scripts/llm_corpus.py`, `configs/llm_models/agy-hydrogen-codex.toml`, `configs/fact_banks/banco-v2.json`). Nada pago, nada baixado, nenhuma chave: as duas CLIs rodam nas assinaturas do usuário.

| papel | CLI | modelo | família |
|---|---|---|---|
| escritor, reparo de frase e autor das perguntas | `agy` 1.5.19 | gemini-4-hydrogen-low | gemini |
| verificador da regra 2, respondedor e juiz do filtro | `codex` 0.172.0 (`codex-cli 0.172.0`) | gpt-6-luna | openai |

Nenhuma das duas CLIs controla temperatura nem semente (`temperature_controllable: false`, `seed_controllable: false` nos manifestos). Uma reexecução se reproduz a partir de `runs/agy/cache.sqlite`, não a partir dos modelos.

## Comandos

1. Execução (reconstruída a partir dos manifestos; não há log desta execução em `runs/agy-v2/`):
   `PYTHONUNBUFFERED=1 PYTHONPATH=. py -3.11 scripts/llm_corpus.py --model-set agy-hydrogen-codex --limit 5 --runs-dir runs/agy-v2 --cache runs/agy/cache.sqlite --bank configs/fact_banks/banco-v2.json --facts-per-page 3,4`
   (as palavras por fato ficam no padrão, 120; semente 20260915; 4 páginas por documento; densidade mixed). Estágios: write, filter e review; o pacote de revisão (`REVIEW_pt.md`, `REVIEW_en.md`) saiu do próprio estágio review, então `scripts/llm_review_packet.py` não precisou ser rodado.
2. Cópia para esta pasta: os arquivos já estavam aqui (15:28) e foram conferidos byte a byte com `cmp` e `diff -r` contra `runs/agy-v2/agy-hydrogen-codex/20260915/` e `runs/agy-v2/_shared/20260915/shared.json`: todos idênticos.
3. `grep -rniE` nesta pasta pelo caminho da pasta de usuários do Windows (com `\` e com `/`), pelo diretório home do Linux, pelo nome do usuário, por endereços `10.x.x.x` e por padrões de chave e token (OpenAI, Google, GitHub, campo de chave de API, cabeçalho bearer): nada encontrado. Os caminhos que aparecem nos manifestos são relativos (`runs\agy-v2\…`, `runs\agy\cache.sqlite`).
4. Auditoria, exclusões e tamanhos: leitura manual (abaixo) e um script local de medida (sem modelo) que gerou `tamanho_paginas.csv`.

Duração (horários dos arquivos): esqueletos 14:28:49, fim do review 15:27:16, cerca de 58,5 min. write pt 1697 s, write en 1161 s (cada um com a checagem da regra 2); os estágios filter (1753 s cada) correm em paralelo com o write.

## Banco de fatos

`configs/fact_banks/banco-v2.json` (versão 2), `bank_sha256` = `99f08e941beee5a8524cac8b79e2a197a37b6d9c89c9e4a975205c419d5b3891` (hash do banco carregado, com chaves ordenadas; não é o hash dos bytes do arquivo). 3 a 4 fatos por página, 120 palavras por fato.

**Aviso:** os fatos novos do banco v2 (12 por tópico, rascunho em `docs/fase-2/banco-fatos-rascunho.md`) foram redigidos por modelo e **não foram revisados pelo autor**. O campo `review.status` do JSON diz "rascunho redigido por modelo, não revisado pelo autor; fatos com ⚠ excluídos" (18 fatos marcados ⚠ ficaram de fora). Este teste mede o escritor e o verificador, não a correção do banco.

## Verificador da regra 2 (decisão 0010)

Para cada página, o gpt-6-luna rotula cada frase como `fact:<k>`, `link` ou `new` contra os fatos declarados. Uma frase `new` é removida ou reescrita sozinha pelo escritor, e a página é checada de novo, até 2 reparos. Uma página que perde a estrutura ou um fato é escrita de novo uma vez. O documento é excluído quando uma página não se recupera.

Calibração (`experiment/results/calibracao-regra2/resultado_agy-hydrogen-codex_v2.json`, 20 páginas, 355 frases rotuladas pelo autor): revocação de `new` 0,92 (limite ≥ 0,90, passou) e falso positivo em `link` 0,16 (limite ≤ 0,10, não passou). O critério deu NOT ACCEPTED, e o verificador foi **aceito pelo usuário** mesmo assim.

| | pt | en | v1 pt | v1 en |
|---|---|---|---|---|
| páginas checadas | 20 | 20 | 20 | 20 |
| PASS na primeira checagem | 10 | 12 | 4 | 8 |
| reparadas por frase | 10 | 7 | (reescrita inteira) | |
| refeitas do zero | 0 | 1 | | |
| PASS depois do reparo | 9 | 7 | 12 | 11 |
| páginas irrecuperáveis | 1 (004 s02) | 1 (000 s01) | 4 | 1 |
| documentos mantidos | 4 de 5 | 4 de 5 | 1 de 5 | 4 de 5 |

Falhas na primeira checagem por estrutura: pt tabela 5/8, lista 2/4, derivação 2/5, prosa 1/3; en tabela 4/8, lista 2/4, derivação 2/5, prosa 0/3. No v1, a derivação era a estrutura que mais falhava (6/7 e 5/7); agora é a tabela.

Os rótulos por frase de cada checagem (com `labels`, `covered`, `missing` e a resposta crua `raw`), o histórico de reparo (`history`: check, repair com a ação por frase, redo) e o veredito final estão em `<língua>/write/sections.json`, por página. O bloco `rule2` de `<língua>/filter/manifest.json` traz o resumo e as exclusões com as frases citadas e o texto da página.

## Chamadas por provedor (dos manifestos)

| | write pt | write en | filter pt | filter en | ao vivo | em cache | segundos | tokens entrada / saída |
|---|---|---|---|---|---|---|---|---|
| agy gemini-4-hydrogen-low (escritor, reparo, perguntas) | 33 / 0 | 30 / 0 | 42 / 19 | 32 / 27 | 137 | 46 | 1310 | 2,61 M / 186 k |
| codex gpt-6-luna (regra 2, respondedor, juiz) | 33 / 0 | 30 / 0 | 206 / 0 | 205 / 0 | 474 | 0 | 4149 | 7,91 M / 246 k |

Média de cerca de 9,6 s por chamada do agy e 8,8 s por chamada do codex. Cada chamada do codex carrega cerca de 16 mil tokens do prompt base dele, então a contagem de tokens não se compara com uma execução por API. Não houve erro de cota nem de autenticação.

## Os cinco critérios

| critério | valor neste teste | limite | resultado | v1 agy (`../2026-11-28-llm-agy-teste/`) | Ministral teste 2, execução A (`../2026-11-28-llm-opcao1-teste2/`) |
|---|---|---|---|---|---|
| (a) documentos mantidos | 8 de 10 = 80% (pt 4/5, en 4/5) | ≥ 80% | **passou** (no limite) | 5/10 = 50%, não passou | 10/10, mas sem checagem da regra 2 |
| (b) páginas aprovadas na auditoria | 9 de 10 = 90% (pela letra da especificação; 10/10 se a fórmula de van der Waals contar como formalização) | ≥ 95% | **não passou** | cerca de 7/8 lidas (pt-001 p2 perdeu parte do fato), não passou | 1/40 (32 violam a regra 2, 7 erros factuais), não passou |
| (c) páginas acima de 2000 caracteres | 21 de 32 mantidas (pt 12/16, en 9/16) | todas | **não passou** | 0/20, não passou | 40/40, passou |
| (d) todos os fatos presentes nas páginas mantidas | sim: 32/32 páginas cobrem todos os fatos pelo verificador (`missing` vazio); nas 10 auditadas, nenhum fato ausente nem deformado | todos | **passou** | não (pt-001 p2 perdeu "não convergem em Q") | sim, com 1 fato deformado (en-000 p3) |
| (e) perguntas aceitas, com multi-hop | pt 57/61 = 93% (multi-hop 5/6), en 58/59 = 98% (multi-hop 3/3) | ≥ 60%, com multi-hop | **passou** | en 37/37 com 6/6 multi-hop; pt 3/4 sem multi-hop: passou só em en | pt 28/41 = 68%, en 26/41 = 63%, multi-hop 5/6 cada: passou |

Comparado ao v1, a regra 2 agora mantém 8 de 10 documentos, em vez de 5, e as páginas saíram cerca de 3 vezes mais longas. Os critérios (b) e (c) ainda não passam.

## Auditoria (item 2): 10 páginas mantidas, 5 por língua

Cada página foi lida frase a frase contra os fatos declarados dela, pela especificação de `ALLOWED` e `FORBIDDEN` (`ai_librarian/experiment/llm_writer.py`). Enquadramento avaliativo conta como ligação. Um passo de derivação que decorre só dos fatos é permitido. Uma fórmula só conta como "notação formal do próprio fato" se usa os símbolos que o fato dá.

| página | estrutura, fatos, caracteres | frases novas | frases erradas como afirmação | fatos ausentes ou deformados | veredito | verificador |
|---|---|---|---|---|---|---|
| pt-000 s00 Esperança | prosa, 4, 2646 | nenhuma | nenhuma | nenhum | aprovada | PASS (depois de 1 reparo). Concorda; o reparo removeu "Quanto maior for o valor positivo de t, menor se torna o limitante", um passo de derivação permitido (falso positivo) |
| pt-000 s01 Leis dos gases | derivação, 4, 2561 | a equação "(P + an²/V²)(V − nb) = nRT" e a frase que diz que "an²/V²" corrige as atrações e "nb" o volume: o fato não dá a forma dos termos nem as constantes a e b (correto em física, mas é informação além do banco); leve: "incorpora os dois fatores físicos que explicam por que os gases reais se comportam de modo distinto" (ligação causal entre os fatos 1 e 2 que os fatos não fazem) | nenhuma | nenhum | **reprovada** | PASS (rotulou a equação `fact:1`). Discorda |
| pt-001 s00 Sequências de Cauchy | tabela, 4, 2418 | nenhuma | leve: "A completude e o fato de o espaço ser não vazio asseguram… a existência e a unicidade", mas a unicidade vem da contração | nenhum (o fato 2 aparece inteiro, com "não convergem em Q", ao contrário do v1) | aprovada (com ressalva) | PASS. Concorda |
| pt-002 s03 Estimadores | lista, 4, 2752 | nenhuma; limítrofes: "E(X̄) = μ" (formaliza "não viesado") e "mesmo utilizando o denominador n − 1…, a extração da raiz quadrada resulta em… viés" (insinua, sem afirmar, que S² é não viesado) | nenhuma | nenhum | aprovada | PASS de primeira. Concorda |
| pt-003 s01 Supremo | tabela, 3, 1891 | nenhuma ("O conceito de supremo é fundamental…" é enquadramento; "{x_k : k ≥ n} é não vazio e limitado superiormente, pois a sequência é limitada" é derivação dos fatos 2 e 3) | nenhuma | nenhum | aprovada | PASS (depois de 1 reparo). Concorda |
| en-001 s01 Cauchy sequences | tabela, 3, 2396 | nenhuma | nenhuma | nenhum | aprovada | PASS depois de refeita. Concorda; a primeira checagem marcou a tabela inteira (que só repete os 3 fatos) como `new` (falso positivo), o reparo a removeu, a estrutura se perdeu e a página foi refeita |
| en-002 s00 Cauchy sequences | lista, 4, 2477 | nenhuma | nenhuma | nenhum | aprovada | PASS de primeira. Concorda (a lista traz Banach antes da frase que o introduz: ordem, não conteúdo) |
| en-002 s01 Expectation | derivação, 4, 1974 | nenhuma ("Zero covariance is therefore a necessary condition… rather than a sufficient one" é derivação do fato 1) | nenhuma | nenhum | aprovada | PASS (depois de 1 reparo). Concorda; o reparo removeu, com razão, "gives a measure of how the two variables vary together" |
| en-003 s03 Supremum | tabela, 3, 1559 | nenhuma | nenhuma | nenhum | aprovada | PASS de primeira. Concorda (a tabela deixa "—" para o supremo, que nenhum fato define: correto) |
| en-004 s03 Expectation | prosa, 3, 1827 | nenhuma ("it follows… that independent variables have zero correlation, while zero correlation does not imply independence" é derivação dos fatos 1 e 2) | leve: "By this definition, the correlation coefficient always lies between −1 and 1", mas a cota não decorre só da definição (é Cauchy–Schwarz) | nenhum | aprovada (com ressalva) | PASS de primeira. Concorda |

Veredito da auditoria: 9 de 10 aprovadas (90%), abaixo dos 95% do critério (b). A única reprovada (pt-000 s01) traz a equação de van der Waals explícita, que o verificador aceita como notação do fato. A mesma equação aparece em en-000 s01, também rotulada `fact:1`. Duas aprovadas têm imprecisões leves que não mudam o veredito. Nenhuma página auditada traz exemplo numérico, lei vizinha, teorema de fora ou definição nova. Os 10 rótulos finais do verificador são PASS; a discordância é só em pt-000 s01.

Inconsistências do verificador vistas na leitura:
1. A mesma frase recebe rótulos diferentes em páginas diferentes. "Quando a pressão é elevada e a temperatura é reduzida, o afastamento… torna-se evidente" é `fact:2` em pt-000 s01; com "ou" no lugar de "e", é `new` em pt-004 s02.
2. Passos de derivação permitidos são removidos (pt-000 s00), enquanto uma fórmula com símbolos fora do fato passa (pt-000 s01, en-000 s01).
3. O rótulo não é estável entre checagens: frases presentes desde a primeira versão só são marcadas na segunda ou na terceira (pt-004 s02, abaixo).

## Exclusões (item 3)

**synth_pt_mixed_20260915_004, s02 (Leis dos gases, lista, 4 fatos).** Histórico: a 1ª checagem marcou 1 frase ("Quando a pressão é elevada **ou** a temperatura é reduzida…": o "ou" afrouxa o "e" do fato, marcação razoável), removida. A 2ª marcou 3 frases que já estavam na página desde o início ("recorre-se à descrição microscópica…", "Essa relação estabelece a base…", "obtém-se uma medida característica…"; são ligações, falsos positivos), removidas. A 3ª marcou outras 3, também presentes desde o início:
- "Assim, a validade do modelo ideal restringe-se a cenários que evitam essas condições de alta pressão e baixa temperatura." É a contrapositiva do fato 1, um passo de derivação: **falso positivo**.
- "O cálculo dessa grandeza exige, naturalmente, o valor numérico da constante que aparece no numerador." É uma ligação entre os fatos 3 (R está na fórmula) e 4 (o valor de R): **falso positivo**.
- "Esse valor numérico permite avaliar quantitativamente a velocidade quadrática média a partir da temperatura absoluta e da massa molar." É uma ligação dos fatos 3 e 4, sem conteúdo verificável novo: **falso positivo**.

Os 4 fatos estavam cobertos. **A exclusão foi injusta**: três falsos positivos de ligação, a taxa de 0,16 da calibração em ação, somados à instabilidade do rótulo.

**synth_en_mixed_20260915_000, s01 (Gas laws, derivação, 4 fatos).** A 1ª checagem marcou 4 frases. Três eram novas de fato: "the excluded volume nb is no longer negligible" em alta pressão, "the attractions… become more significant" em baixa temperatura e "the van der Waals equation explains why real gases deviate"; a quarta, "how gases escape through a small opening", é limítrofe. A 2ª checagem marcou enquadramentos ("the assumptions of the ideal gas model no longer hold", "a more accurate description is needed", "Together, these relations connect…"), que são falsos positivos. A 3ª marcou uma frase:
- "Equivalently, for two gases at the same temperature, the ratio of their effusion rates equals the square root of the inverse ratio of their molar masses." A razão r₁/r₂ = √(M₂/M₁) decorre de r ∝ 1/√M, mas "at the same temperature" é uma condição que o fato não dá. **Não é falso positivo puro**: é uma adição pequena (e correta). Ao mesmo tempo, o verificador rotulou como `fact:4` a equação em destaque logo depois, com o mesmo conteúdo, e aceitou a equação de van der Waals com an²/V² e nb.

Esta exclusão é defensável pela letra da especificação, mas desproporcional: uma frase removível custou o documento inteiro, e pela mesma letra a fórmula de van der Waals da mesma página deveria ter sido marcada.

Saldo: com a exclusão pt injusta, o critério (a) "verdadeiro" seria 9/10. A exclusão en se sustenta por uma condição nova, mas o mecanismo (excluir em vez de um 3º reparo) pesa demais.

## Tamanho (item 4)

Medida igual à do manifesto (`page_stats`): cada bloco `## ` do documento, com o título e as quebras de linha finais. As palavras são separadas por espaço, com LaTeX incluído. Os valores por página estão em `tamanho_paginas.csv`.

| | páginas | caracteres, média (mín. a máx.) | palavras, média (mín. a máx.) | ≤ 2000 caracteres | palavras por fato (pedido 120) |
|---|---|---|---|---|---|
| pt mantidas | 16 | 2276 (1825 a 2752) | 382 (306 a 440) | 4 | 113 |
| en mantidas | 16 | 2139 (1296 a 2681) | 366 (216 a 456) | 7 | 106 |
| v1 pt / en mantidas | 4 / 16 | 629 / 754 | 101 / 125 | 4 / 16 | |
| Ministral teste 2 pt / en | 20 / 20 | 3468 / 3978 | 533 / 607 | 0 / 0 | |

Páginas mantidas abaixo do chunk, por número de fatos e estrutura:

| fatos | lista | tabela | derivação | prosa | total |
|---|---|---|---|---|---|
| 3 | 1/1 | 4/9 | 2/4 | 2/3 | 9 de 17 (53%) |
| 4 | 0/5 | 0/4 | 2/5 | 0/1 | 2 de 15 (13%) |

As 11 páginas curtas: pt-000 s02 (lista, 3 fatos, 1892), pt-001 s02 (derivação, 3, 1863), pt-002 s02 (derivação, 4, 1825), pt-003 s01 (tabela, 3, 1891); en-001 s02 (derivação, 3, 1296), en-001 s03 (prosa, 3, 1851), en-002 s01 (derivação, 4, 1974), en-003 s01 (tabela, 3, 1987), en-003 s02 (tabela, 3, 1871), en-003 s03 (tabela, 3, 1559), en-004 s03 (prosa, 3, 1827). O tamanho depende sobretudo do número de fatos. Com 120 palavras por fato, uma página de 3 fatos pede 360 palavras, cerca de 2100 caracteres a 5,9 caracteres por palavra: fica no limite, e qualquer frase removida pelo reparo a derruba. Entre as estruturas, a derivação é a mais curta para o mesmo número de fatos. O escritor entrega em média 0,91 das palavras pedidas (mínimo 0,60, en-001 s02).

Estimativa: supondo que o texto cresce em proporção ao pedido, cada página precisaria de 120 × 2001 / caracteres palavras por fato. Pelo máximo sobre as 32 páginas, **cerca de 185 palavras por fato** fazem todas passarem do chunk (a pior é en-001 s02, com 1296 caracteres). Sem essa página, 155 bastam, e 130 cobrem 90% das páginas. Pela outra conta, 2000 / 5,9 ≈ 340 palavras para 3 fatos, com a pior entrega de 0,60, dá 340 / (0,60 × 3) ≈ 189. Ressalva: páginas mais longas tendem a ter mais frases de ligação, e a taxa de falso positivo em ligação (0,16) faria o verificador marcar mais frases. Outra saída é trocar 3 a 4 fatos por 4 fatos por página: 13/15 das páginas de 4 fatos já passam.

## Arquivos

- `<língua>/write/manifest.json`: modelos, hashes de prompt, resumo da regra 2, tempos e chamadas.
- `<língua>/write/sections.json`: por página, os rótulos de cada checagem com `covered`, `missing` e a resposta crua, o histórico de reparo e `excluded`.
- `<língua>/write/docs_written/`: os 5 documentos escritos, os excluídos inclusive.
- `<língua>/filter/`:
  - `manifest.json`, com o bloco `rule2` (exclusões, frases, histórico, página) e `v1.page_chars`;
  - `filter_report.json`, com as respostas cruas de cada pergunta;
  - `questions.jsonl`;
  - `oracle_labels.json`;
  - `docs_kept/`.
- `REVIEW_pt.md`, `REVIEW_en.md`, `review_manifest.json`, `shared.json` (semente, `bank_sha256`, fatos por página), `agy-hydrogen-codex.toml` e `tamanho_paginas.csv`.
- Fora da pasta: cache, esqueletos e units.
