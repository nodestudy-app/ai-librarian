# Inventário mecânico da fase 2 (T4)

Gerado por leitura dos arquivos em `experiment/`. Nada foi recalculado além dos hashes da seção 5, nenhuma API foi chamada, nada foi baixado. Valores em branco são lacunas reais dos dados gravados.

Legenda das siglas usadas: A (baseline sem reorganização), B (AI-Librarian), C (contexto de seção com embedder e reranker), D (contextualizador), F (seletor sem segmentação), S0/S1/S2 (checkpoints do satélite: sinais de fronteira), E1 (recuperação com os seis braços), E2 (efeito dos sinais contra o oracle de fronteiras).

## 1. Provedores de LLM (experiment/llm_test_2026-09-28/)

Fonte: `en/manifest.json` e `pt/manifest.json`, os dois únicos manifestos com campos writer/filter/judge no repo. Os `filter_report.json` ao lado repetem o veredito por pergunta.

| Língua | Escritor (writer_model, effort) | Filtro (filter_model, effort) | Endpoints | Revisão / hash | Tokens escritor (prompt / completion) | Tokens filtro (prompt / completion) | Chamadas (escritor / filtro) | Cache (hits / misses) | preço entrada US$/Mtok | preço saída US$/Mtok | data da consulta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| en | gemini-3.8-flash, none | qwen3.8-flash, none | generativelanguage.googleapis.com/v1beta/openai; token-plan.ap-southeast-1.maas.aliyuncs.com | writer `2706cbf73814` (prompt 2706cbf7…); question 36ff3fe4…; filter 5ee31908… | 1623 / 240 (agregado) | 46630 / 1304 (agregado) | 16 / 107 | 122 / 123 | | | |
| pt | gemini-3.8-flash, none | qwen3.8-flash, none | idem | idem | 1689 / 302 (agregado) | 51029 / 2042 (agregado) | 16 / 107 | 122 / 123 | | | |

Observações:
- Uso de tokens gravado só como agregado do manifesto, por língua. Não há uso por documento (5 documentos por língua). Para ter por documento seria preciso o cache SQLite (`runs/cache/llm-test-*.sqlite3`), que não está no repo.
- Temperatura 0, seed nulo, `system_fingerprints` vazio, data 2026-09-28.
- Filtro: en 52 perguntas, 35 aceitas, 17 rejeitadas (16 ANSWERED_ELSEWHERE e 1 INCOMPLETE); pt 52, 35 aceitas, 17 rejeitadas (17 ANSWERED_ELSEWHERE).
- Os dois manifestos apontam `bank_sha256` 8274e20e…; esse arquivo não existe no repo.

## 2. Corpora e manifestos dos relatórios de experiment/results/2026-11-27-*/

Todos os corpora: 40 documentos, densidade mista, 4 páginas, língua pt, writer `template-1`, bank_sha256 `e089703a992cc09563eb00b3c0c72a91fd8360154ec3c363bd798d2587e7e747`. Manifesto de cada corpus em `<pasta>/corpus_c*_manifest.json`. O `code_commit` está nos relatórios de braço (`e1/*.json`, `e2_budget/*.json`, `e1_laya/*.json`), não no manifesto do corpus.

| Relatório (diretório) | Corpus (workload) | Diretório | Semente | n documentos | n perguntas (factuais / multi-hop) | multi_hop_rule | bank_sha256 (corpus) | workload sha256 (gravado) | code_commit (relatórios) |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-27-corpus-template | c1 (runs/c1) | experiment/results/2026-11-27-corpus-template | 20260915 | 40 | 285 (227 / 58) | adjacent | e089703a… | 176905b9… | fd25f27 em e1/ e e2_budget/ (exceto C_s2 e F_s2 com +dirty); e1_laya/ com +dirty |
| 2026-11-27-corpus-regra-multi-hop | c2 (runs/c2) | experiment/results/2026-11-27-corpus-regra-multi-hop | 20260915 | 40 | 252 (227 / 25) | unique-topics | e089703a… | a650c369… | fd25f27+dirty |
| 2026-11-27-corpus-segunda-semente | c3 (runs/c3) | experiment/results/2026-11-27-corpus-segunda-semente | 20261121 | 40 | 261 (233 / 28) | unique-topics | e089703a… | bd1966ca… | fd25f27+dirty |

Observações:
- A regra `adjacent` do c1 foi a de então; o README diz que as 285 perguntas saem byte a byte iguais ao regenerar com `--multi-hop-rule adjacent`. O c1 tem 33 de 58 multi-hop com página concorrente e 11 pares de tópicos perguntados duas vezes; c2 e c3 têm 0 nos dois campos (`multi_hop_labels.json`).
- Os README de 2026-11-27 falam em "25 delas" (c2) e "28 multi-hop" (c3) como subconjunto das perguntas factuais de 227 e 233, o que confere com os totais acima.
- `+dirty` significa árvore com alterações não commitadas no momento da rodada. Os relatórios de 2026-11-27 dizem que rodaram no commit `fd25f27`.
- O `code_commit` de 2026-11-20 e 2026-11-21 (4fb52e2, 9b033a5, 7b86a68, 48e8ed2) não existe como objeto neste clone (`git cat-file` falhou para todos os cinco). Os README dizem que são commits locais. Não foi possível verificar o código dessas rodadas.
- Semente do bootstrap 20260915 em todos os comandos, 10 mil reamostragens (no README de 2026-11-20, 2 mil para AUROC).

## 3. Checkpoints do satélite e provedores abertos

Fonte: `2026-11-20-corpus-template/README.md` e READMEs de `2026-11-27-*`, que citam as mesmas revisões.

| Componente | Identificador | Revisão | Onde está citado | Observação |
|---|---|---|---|---|
| Satélite de pesos (seletor laya) | laya-multilingual | 55cf4c4ebb4ebe31b2550e8bdf3bd21b99753851 | 2026-11-20 e 2026-11-27 (template, regra, segunda semente) | baixado com `--download-laya`, cerca de 680 MB, não está no repo |
| Embedder aberto (A, A+, C, D) | st:sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | e8f8c211226b894fcb81acc59f3b34ba3efd5f42 | decisão 0012, 2026-11-20 e 2026-11-27 | `e1/*.json` grava o mesmo valor em `providers.embedder` |
| Reranker aberto (A, A+, C, D) | ce:cross-encoder/mmarco-mMiniLMv2-L12-H384-v1 | 1427fd652930e4ba29e8149678df786c240d8825 | decisão 0012, 2026-11-20 e 2026-11-27 | mesmo caso do embedder |
| Checkpoint S0 | runs/sat/s0 | não gravada | 2026-11-20 README (`satellite fit --signal s0`) | `runs/` fora do git; não está no repo |
| Checkpoint S1 | runs/sat/s1 | não gravada | idem | `--like runs/sat/s0` |
| Checkpoint S2 | runs/sat/s2 | não gravada | idem | `--labels runs/sat/labels.json` |

Nenhum checkpoint tem revisão ou hash gravado; a identidade deles é só o caminho e o comando de ajuste.

## 4. Tempos gravados (compute.wall_seconds), para a fase 2c

Todos os manifestos gravam `device: cpu`. Nenhum manifesto grava tempo de CPU separado do tempo de parede. Por isso a coluna de CPU fica vazia.

| Braço / ajuste | Arquivo de origem | wall_seconds | CPU (s) |
|---|---|---|---|
| Satélite S0 (ajuste) | 2026-11-20-ancoras-publicas/s0_manifest.json; 2026-11-20-corpus-template/e2/s0_manifest.json | 486.2 | |
| Satélite S1 (ajuste) | 2026-11-20-ancoras-publicas/s1_*.json; e2/s1_manifest.json | 838.0 | |
| Satélite S2 (ajuste) | 2026-11-20-corpus-template/e2/s2_manifest.json | 670.8 | |
| Satélite S3 (ancoras, todas as fontes) | 2026-11-20-ancoras-publicas/s3_manifest.json | 3170.6 | |
| Curva S3 n=8 | 2026-11-20-ancoras-publicas/curva/s3_n8_manifest.json | 1370.3 | |
| Curva S3 n=16 | 2026-11-20-ancoras-publicas/curva/s3_n16_manifest.json | 1944.5 | |
| Curva S3 n=64 | 2026-11-20-ancoras-publicas/curva/s3_n64_manifest.json | 5032.7 | |
| jev (avaliação de fronteira) | 2026-11-20-ancoras-publicas/jev_manifest.json | 12.2 | |
| B sob S0 (satelite.compute) | 2026-11-27-corpus-template/e2_budget/B_s0.json (e cópias em 2026-11-27-corpus-regra-multi-hop/ e segunda-semente/) | 486.2 | |
| B sob S1 (satelite.compute) | idem B_s1.json | 838.0 | |
| B sob S2 (satelite.compute) | idem B_s2.json | 670.8 | |

Os tempos de A, C, D e F não estão gravados nos relatórios de 2026-11-27 (só o satélite de B tem `compute`). Os relatórios de braço em `e1/` não têm `wall_seconds`.

## 5. Conferência de hashes (experiment/results/)

Procedimento: coletei todo valor de 64 hex em campo com "sha" no nome, em todos os JSON de `experiment/results/`, e recalculei o sha256 de todos os arquivos do repo (exceto `.git`) para ver se algum bate.

Resultado: nenhum dos 11 valores gravados existe como arquivo no repo. Portanto nenhum arquivo de `experiment/results/` foi verificado como ok ou difere. Os valores gravados são:

| Valor gravado (prefixo) | Campo | Em que arquivos | Por que não está no repo |
|---|---|---|---|
| 176905b9… | workload.sha256 | 2026-11-20 e 2026-11-27 e1/e2_budget (corpus c1) | hash do diretório `runs/c1`, fora do git |
| a650c369… | workload.sha256 | 2026-11-21 e 2026-11-27 regra (c2) | `runs/c2`, fora do git |
| bd1966ca… | workload.sha256 | 2026-11-21 e 2026-11-27 segunda semente (c3) | `runs/c3`, fora do git |
| e089703a… | bank_sha256 | todos os corpus_c*_manifest.json e relatórios | banco de fatos, não versionado neste repo |
| 74f6fe74… | context_prompt_sha256 | e1/D.json | prompt do contextualizador, sem arquivo correspondente |
| 873533aa… | source_sha256 | 2026-11-20 ancoras (choi, qasper) | fonte externa de dataset |
| 9a39de23… | source_sha256 | 2026-11-20 ancoras (wiki50) | fonte externa de dataset |

Não verificado: os hashes de prompt do LLM test (`prompts_sha256` em `llm_test_2026-09-28/*/manifest.json`, 2706cbf7…, 36ff3fe4…, 5ee31908…) e o bank_sha256 8274e20e… também não casam com nenhum arquivo do repo. Não procurei o texto do prompt para comparar por conteúdo. O hash do workload `runs/` não pode ser recalculado sem a pasta.

## 6. Lacunas e pontos a confirmar

- Preços e data da consulta: vazios, como pedido. Nenhuma consulta foi feita.
- O `git status` do worktree mostra `M ai_librarian/experiment/budget.py`, uma alteração não commitada que eu não fiz. Não toquei nela.
- Os commits de código das rodadas de 2026-11-20 e 2026-11-21 não estão neste clone.
- Os checkpoints S0, S1, S2 e a pasta `runs/` não estão no repo; não há como conferir os artefatos binários.
