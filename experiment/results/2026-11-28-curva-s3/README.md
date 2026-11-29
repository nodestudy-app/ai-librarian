# Curva de dados de S3 (item 2b.2, decisão 0021)

S3 ajustado com 8, 16, 32, 64, 128 e 256 artigos do `train` do Wiki-727K, cinco sementes por tamanho (20260915, 20261211, 20261212, 20261213, 20261214; 30 ajustes), avaliado em WIKI-50, Wiki-727K (`test`), Choi e QASPER, contra S0 e S1 (checkpoints da 0018). O resultado está em `curve_s3.md` (tabelas) e `curve_s3.json` (por semente, com os dois intervalos).

## Máquinas e ambiente

Três máquinas (lab3, lab5, lab6), cada uma com uma NVIDIA RTX A4000, torch 2.15.0+cu132, commit `d1244fa` (`dados/env_lab*.txt`). Os 30 ajustes foram repartidos assim (tamanho:semente):
- lab3: 8:20261211, 8:20261214, 16:20260915, 16:20261213, 32:20261212, 64:20260915, 64:20261213, 128:20261212, 256:20260915, 256:20261213
- lab5: 8:20261212, 16:20261211, 16:20261214, 32:20261213, 64:20261211, 64:20261214, 128:20261213, 256:20261211, 256:20261214
- lab6: 8:20260915, 8:20261213, 16:20261212, 32:20260915, 32:20261211, 32:20261214, 64:20261212, 128:20260915, 128:20261211, 128:20261214, 256:20261212

## Comandos, na ordem

```bash
# 1. Download e hashes (por máquina); dados/dl.sha tem os hashes e dados/anchors_tree.txt o número de arquivos e o hash da árvore
sha256sum koshorek_folder.zip repo.tar.gz qasper-train-dev-v0.3.tgz wiki_727K.tar.bz2 wiki_test_50.tar.bz2
# 2. Amostra determinística do Wiki-727K e do WIKI-50
python scripts/koshorek_subset.py --tar-727k wiki_727K.tar.bz2 --tar-50 wiki_test_50.tar.bz2 --out eval/anchors \
    --train-stride 100 --dev-stride 100 --test-stride 50
# 3. Por máquina, para cada (N, SEED) da lista acima: ajuste e as quatro avaliações (GPU)
python -m ai_librarian satellite fit --signal s3 --dev runs/dev --anchor wiki727k --anchor-limit N --anchor-dev-docs 20 \
    --seed SEED --like runs/sat/s0 --out runs/sat/s3_nN_sSEED
python -m ai_librarian satellite eval --model runs/sat/s3_nN_sSEED --anchor wiki50 --save-scores --report s3_nN_sSEED_wiki50.json
python -m ai_librarian satellite eval --model runs/sat/s3_nN_sSEED --anchor wiki727k --anchor-limit 200 --sample-seed 20260915 --save-scores --report s3_nN_sSEED_wiki727k.json
python -m ai_librarian satellite eval --model runs/sat/s3_nN_sSEED --anchor choi --anchor-limit 40 --sample-seed 20260915 --save-scores --report s3_nN_sSEED_choi.json
python -m ai_librarian satellite eval --model runs/sat/s3_nN_sSEED --anchor qasper --anchor-limit 40 --sample-seed 20260915 --save-scores --report s3_nN_sSEED_qasper.json
#    S0 e S1: o mesmo eval com --model runs/sat/s0 e runs/sat/s1, relatórios s0_<âncora>.json e s1_<âncora>.json
# 4. Junção: S0 e S1 de lab3 e os 120 relatórios de S3 numa pasta (relatorios/); as cópias de S0 e S1 de lab5 e lab6 em relatorios/copias_s0_s1/
# 5. Análise
PYTHONPATH=. py -3.11 scripts/curve_s3.py relatorios --out-dir . --n-boot 10000 --seed 20260915
```

Os comandos 1 a 3 são reconstruídos da 0021 e do README de `2026-11-20-ancoras-publicas`; os scripts que cada máquina rodou não vieram nos pacotes (só `times.tsv`, `env.txt`, `dl.sha`, `anchors_tree.txt`, `SUBSET_*.json`, os manifestos e os relatórios), então os argumentos exatos de `fit` (por exemplo `--anchor-dev-docs 20`) estão nos manifestos (`manifestos/<máquina>/`), e não em um log de linha de comando.

## Conferências

- 30 ajustes (6 tamanhos x 5 sementes), cada um em uma só máquina, com relatório nas quatro âncoras e manifesto: sim (120 relatórios, 30 manifestos S3).
- S0 e S1 iguais nas três máquinas: AUROC, F1, Pk, Pk agregado, limiar, temperatura, número de artigos e escores por artigo idênticos nas quatro âncoras (8 relatórios x 3 máquinas).
- Dispositivo: os 30 manifestos de S3 e os relatórios de S3 gravam `compute.device = cuda`, GPU NVIDIA RTX A4000, torch 2.15.0+cu132. Os manifestos e relatórios de S0 e S1 gravam `cpu`, que é o dispositivo em que esses checkpoints foram ajustados (0018); o dispositivo da avaliação deles não está gravado em outro lugar (os tempos de `eval` de S0/S1, 14 a 48 s, são os de S3 em GPU).
- Commit `d1244fa` nas três máquinas (primeira linha de `env.txt`).
- Hashes baixados: `koshorek_folder.zip` b3080b0a..., `repo.tar.gz` 1c734635..., `qasper-train-dev-v0.3.tgz` a28fdf96... e a árvore de anchors (8.946 arquivos, hash `a769fec0...`) iguais nas três; `SUBSET_wiki50.json` e `SUBSET_wiki727k.json` com o mesmo sha256 nas três (`dados/`). O hash do `wiki_727K.tar.bz2` (873533aa...) está nos relatórios.
- Mesmos artigos de avaliação: `analyse` recusa pares de relatórios que não pontuem os mesmos artigos na mesma ordem, e rodou sem erro.

## Tempos (`times.tsv`: máquina, tipo, modelo, âncora, segundos, código de saída; todos os códigos 0)

Ajuste (média, mínimo..máximo entre as 5 sementes, nas três máquinas): 8 artigos 38 s (27..52); 16: 50 s (36..64); 32: 86 s (61..130); 64: 163 s (115..196); 128: 295 s (211..344); 256: 555 s (485..619). Cada avaliação leva 14 a 48 s (WIKI-50 ~16 s, Wiki-727K com 200 artigos ~48 s, Choi ~19 s, QASPER ~28 s). Total por máquina: lab3 ajustes 2.069 s e avaliações 1.314 s; lab5 1.808 s e 1.219 s; lab6 2.059 s e 1.431 s. A análise (`curve_s3.py`, 10.000 reamostras) levou cerca de 70 minutos em CPU, com outros processos rodando.

## Desvios da 0021

- A âncora Wiki-727K usa 200 artigos do `test` (`--anchor-limit 200`, semente de amostra 20260915), não os 1.459 da amostra, por tempo. Os 200 são os mesmos para todos os modelos, inclusive S0 e S1.
- A semente do bootstrap é 20260915 e `n_boot` 10.000, como na 0021; o intervalo de dois níveis é o de `curve_s3.py` (sementes e artigos).

## Arquivos

- `curve_s3.json`, `curve_s3.md`: a análise.
- `relatorios/`: 128 relatórios com escores por artigo (S0, S1 de lab3 e S3), mais `copias_s0_s1/lab5` e `lab6` (as cópias de S0 e S1). Soma de 14 MB, abaixo de 30 MB, então todos têm escores.
- `manifestos/lab3|lab5|lab6/`: manifestos dos checkpoints, sem pesos (S0, S1 e S3 de cada máquina).
- `times.tsv`, `dados/` (`dl.sha`, `anchors_tree.txt`, `env_lab*.txt`, `SUBSET_*.json`).
Nenhum dado dos conjuntos nem pesos foram copiados.
