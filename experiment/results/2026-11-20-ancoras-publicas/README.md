# Relatórios de 2026-11-20: o satélite e o Jev nas âncoras públicas de segmentação

Estes são os relatórios que a seção de texto humano do relatório da fase 1 cita: S0, S1, S3 e o Jev zero-shot, pontuados em três conjuntos públicos escritos por pessoas (WIKI-50, Choi e QASPER) contra o rótulo que cada um traz, com o piso de nunca dividir e o piso aleatório ao lado de cada $P_k$. Nenhum dado de estudante entra aqui: são releases públicas de terceiros, baixadas de suas fontes, e `data/human/` continua vazio (decisões 0003 e 0014).

O Jev entra só com os agregados e as comparações pareadas. Os escores por janela dele e o cache de respostas não são publicados, porque o acordo do fornecedor restringe o uso da saída do serviço (decisão 0014), e `jev_*.json` diz isso em `scores_omitted`. Os de S0, S1 e S3 trazem os escores, e `comparisons.jsonl` guarda cada comparação pareada, com o comando no campo `label`.

## O que cada relatório leu

WIKI-50 é o conjunto de teste de 50 artigos de Koshorek et al. (2018), lido como o repositório deles lê (nível 2 de título, sem a preface e sem as linhas de lista, fórmula e código). O Choi é o de Choi (2000), na cópia que o repositório de Koshorek distribui, só os 920 arquivos `.ref`: 40 documentos sorteados com a semente 20260915 (`--anchor-limit 40`). O QASPER é o de Dasigi et al. (2021): a unidade é o parágrafo e a fronteira é a mudança de seção, 40 artigos sorteados pela mesma semente de 1.168 disponíveis. Os hashes das releases: o `wiki_727K.tar.bz2` `873533aa…`, o `wiki_test_50.tar.bz2` `9a39de23…` (a amostra de 5.826, 687 e 1.459 artigos de train, dev e test, com os passos 100, 100 e 50, está em `SUBSET.json` da pasta local), o `repo.tar.gz` do repositório de Koshorek `1c734635…`, o `qasper-train-dev-v0.3.tgz` `a28fdf96…` e, não usados aqui, o `MultiHopRAG.json` `03cfb492…` e o `corpus.json` `20b61b5a…`.

A curva de dados de S3 está em `curva/`: o mesmo ajuste com 8, 16 e 64 artigos (`--anchor-limit 8`, `16` e `64`, 853, 1.135 e 3.912 janelas, 162, 213 e 735 passos, 1.370 s, 1.945 s e 5.033 s em CPU), avaliado nos mesmos três conjuntos com as mesmas amostras, e `curva/comparisons.jsonl` guarda as diferenças pareadas com S1 e S0; o ponto de 32 artigos é o da pasta principal. Cada tamanho é uma execução, e os menores estão contidos nos maiores. S3 do ponto principal foi treinado em 32 artigos do `train` do Wiki-727K (2.678 janelas, 504 passos, 3.171 s em CPU), com a época, a temperatura e o limiar escolhidos em 20 artigos do `dev` do mesmo conjunto; a curva não chega aos 128 artigos da decisão 0012. S0 e S1 são os checkpoints da rodada do corpus template (`../2026-11-20-corpus-template/`), e o Jev é o `jev-1.14.0` que respondeu a `jev-latest`, com a pergunta de S0 (`noul_same_en`), a temperatura e o limiar ajustados no mesmo corpus de desenvolvimento sintético. Nenhum modelo foi ajustado nas âncoras de teste, e nenhum limiar foi escolhido nelas.

## Comandos, na ordem em que rodaram

O carregador do Choi é o que lê só os `.ref`, e o scorer do Jev é o de `ai_librarian/segmenter/jev.py`; a chave do Jev vem de uma variável de ambiente e não aparece em nenhum comando.

```bash
python scripts/koshorek_subset.py --tar-727k wiki_727K.tar.bz2 --tar-50 wiki_test_50.tar.bz2 --out eval/anchors \
    --train-stride 100 --dev-stride 100 --test-stride 50
python -m ai_librarian satellite fit --signal s3 --dev runs/dev --anchor wiki727k --anchor-limit 32 --anchor-dev-docs 20 \
    --like runs/sat/s0 --out runs/sat/s3
python -m ai_librarian satellite fit --signal s0 --scorer jev --like runs/sat/s0 --dev runs/dev --out runs/sat/jev
python -m ai_librarian satellite eval --model runs/sat/<s0|s1|s3|jev> --anchor wiki50 --save-scores --report <modelo>_wiki50.json
python -m ai_librarian satellite eval --model runs/sat/<s0|s1|s3|jev> --anchor choi --anchor-limit 40 --save-scores --report <modelo>_choi.json
python -m ai_librarian satellite eval --model runs/sat/<s0|s1|s3|jev> --anchor qasper --anchor-limit 40 --save-scores --report <modelo>_qasper.json
python -m ai_librarian satellite compare --a <modelo>_<âncora>.json --b <outro>_<âncora>.json --metric auroc
```

`window_lengths.json` é a saída de `python scripts/window_lengths.py --out window_lengths.json` sobre as mesmas amostras: quantas janelas de cada âncora passam do espaço que o estado tem na entrada de 1024 tokens do modelo (0 de 2.726 no WIKI-50, 0 de 3.032 no Choi, 13 de 1.728 no QASPER, nenhuma com o lado direito perdido).

A semente do bootstrap é 20260915 e são 2 mil reamostragens sobre os artigos.
