# Corpus por LLM da fase 2b, 2026-11-28 (40 documentos por língua, Hydrogen + GPT-6 Luna, banco de fatos v2)

O corpus da decisão [0020](../../../docs/decisions/0020-o-corpus-por-llm-escreve-com-hydrogen-e-verifica-a-regra-2-frase-a-frase.md), entrada da 2b.3 e da 2b.5. Nada pago, nada baixado, nenhuma chave: as duas CLIs rodam nas assinaturas do usuário. Código: branch `claude/ai-librarian-fase-2-orquestration-9e85f8`, commit `8f29741` (`--docs i/n` e `--merge-parts n`).

| papel | CLI | modelo | família |
|---|---|---|---|
| escritor, reparo de frase e autor das perguntas | `agy` | gemini-4-hydrogen-low | gemini |
| verificador da regra 2, respondedor e juiz do filtro | `codex` | gpt-6-luna | openai |

Nenhuma das duas CLIs controla temperatura nem semente; uma reexecução se reproduz a partir dos caches `runs/agy/cache_<língua>_p<i>.sqlite` (não versionados), não a partir dos modelos.

## Comandos

1. Seis processos locais em paralelo, três por língua, cada um com um terço dos documentos e um cache próprio (início 18:20, fim do último 19:13):
   `PYTHONUNBUFFERED=1 PYTHONPATH=. py -3.11 scripts/llm_corpus.py --model-set agy-hydrogen-codex --languages <pt|en> --runs-dir runs/agy-v2-full --cache runs/agy/cache_<pt|en>_p<i>.sqlite --bank configs/fact_banks/banco-v2.json --facts-per-page 3,4 --docs <i>/3`
   Logs: `part_<língua>_<i>.log`.
2. Junção das partes e revisão:
   `PYTHONPATH=. py -3.11 scripts/llm_corpus.py --model-set agy-hydrogen-codex --languages pt en --runs-dir runs/agy-v2-full --bank configs/fact_banks/banco-v2.json --facts-per-page 3,4 --merge-parts 3`
   Log: `merge.log`.
3. Cópia de `runs/agy-v2-full/agy-hydrogen-codex/20260915/filter/<língua>` para `<língua>/filter/` e do pacote de revisão (`REVIEW_pt.md`, `REVIEW_en.md`, `review_manifest.json`). O estágio `write/` (intermediário) fica só em `runs/`.
4. Busca nesta pasta por caminhos de usuário, nome do usuário, endereços de rede privados e padrões de chave ou token: nada encontrado.
5. `tamanho_paginas.csv`: caracteres por página dos documentos aceitos, medido por um script local (sem modelo).

Semente 20260915, 40 documentos de 4 páginas por língua, densidade mixed, 3 a 4 fatos por página, 120 palavras por fato, banco `99f08e941bee`.

## Resultado

| | pt | en |
|---|---|---|
| documentos aceitos | 34 de 40 | 37 de 40 |
| páginas checadas pela regra 2 | 160 | 160 |
| passaram de primeira | 75 | 87 |
| reparadas por frase | 85 | 72 |
| refeitas do zero | 3 | 2 |
| irrecuperáveis (documento excluído) | 6 | 3 |
| perguntas aceitas pelo filtro | 452 de 474 (4,6% rejeitadas) | 493 de 513 (3,9% rejeitadas) |
| factuais aceitas | 432 | 475 |
| multi-hop aceitas | 20 | 18 |
| caracteres por página, mediana [p10; p90] | 2030 [1529; 2749] | 1930 [1535; 2583] |

As rejeições do filtro são quase todas `ANSWERED_ELSEWHERE` (o fato se repete em outra página); a maior taxa é em `supremum` (11,7% pt, 10,5% en). Todas as estruturas pedidas (derivação, lista, prosa, tabela) foram atendidas, com uma derivação não atendida em pt.

## Ressalvas para a leitura

- **As exclusões se concentram em química.** 8 dos 9 documentos excluídos têm a página irrecuperável em leis dos gases ou reagente limitante (pt: 004, 006, 010, 014, 018, 024; en: 000, 012, 018). O corpus aceito tem menos perguntas desses dois tópicos (pt: 25 e 33; en: 38 e 40) que dos quatro de matemática e estatística (81 a 109 cada).
- **Poucas multi-hop:** 20 em pt e 18 em en. Uma leitura de B contra C nas multi-hop deste corpus tem pouca potência; a leitura principal é a factual.
- **As páginas têm cerca de 2000 caracteres**, perto do tamanho do chunk de C (2000 com 300 de sobreposição): um chunk de C cobre perto de uma página, o que aproxima C de F neste corpus.
- O verificador da regra 2 não passou na calibração (falso positivo em `link` 0,16 contra o limite de 0,10) e foi aceito pelo usuário mesmo assim (ver `../2026-11-28-llm-agy-teste-v2/README.md`).
- Os fatos novos do banco v2 foram redigidos por modelo e **ainda não foram revisados pelo autor**.
- As páginas aceitas ainda passam pela auditoria manual do usuário (`REVIEW_pt.md`, `REVIEW_en.md`).
