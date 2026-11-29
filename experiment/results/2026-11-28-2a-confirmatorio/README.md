# Rodada confirmatória da fase 2a (2026-11-28)

Análise pré-registrada (`docs/fase-2/preregistro-2a.md`, seções 4 a 8) sobre a varredura de 1356 execuções (388 células) em cinco corpora confirmatórios de 40 documentos (sementes 20261201 a 20261205) e o catálogo de 200 (ablação, 8.4), com o ambiente da decisão 0019 (seletor do satélite em GPU, o resto em CPU).

## Arquivos

- `confirm_2a.json`, `confirm_2a.md`: saída de `scripts/confirm_2a.py` nos cinco corpora de 40 (regra confirmatória `truncate`).
- `confirm_2a_catalogue200.json`, `confirm_2a_catalogue200.md`: a mesma saída, que o script separa sozinho, para o catálogo de 200 (ablação, sem teste).
- `grid.json`: a grade de `scripts/sweep_2a.py --plan` (idêntica nas quatro máquinas, md5 `5bf24cb342d22722b1336ea7dd90cde1`); os caminhos de relatório são relativos à raiz da árvore juntada.
- `runs_summary.jsonl`: um registro por execução (1356), o que gerou o relatório que entrou na análise: `cell`, `run`, `arm`, `segmenter`, `selector`, `corpus_name`, `status`, `machine`, `code_commit`, `exit_code`, `wall_seconds`, `cpu_seconds`, `tie_seed`, `device`, `selector_device`. Sem `argv` (caminhos da máquina) e sem os registros substituídos (156 execuções refeitas; ver abaixo).

Relatórios crus e corpora não estão aqui: cada máquina guarda os seus na branch `results/2026-11-28-2a-<host>` (host = lab0, lab3, lab5, lab6), em `experiment/results/2026-11-28-2a-confirmatorio/<host>.tar.gz` (relatórios e registros `runs.*.jsonl`) e `<host>-cpu_reference.tar.gz` (relatórios de CPU do seletor do satélite, comparação da decisão 0019, fora da análise). A branch `results/2026-11-28-2a-shard-3` (seletor do satélite em CPU) está fora pela 0019.

## Comandos, na ordem

Os comandos de corpora e de análise são os do pré-registro e de `scripts/confirm_2a.py`. Os da varredura foram reconstruídos das opções de `scripts/sweep_2a.py` e dos registros; a lista exata de células de cada máquina não foi gravada em outro lugar (os arquivos `--cells` são os `runs.<host>.a|b.jsonl`).

```bash
# 1. corpora (pré-registro, seção 3), para cada semente S em 20261201..20261205, e o de 200 com S=20261206 e --n 200
python -m ai_librarian corpus --out runs/c2a_<S> --n 40 --seed <S> --density mixed --pages 4
python scripts/multi_hop_labels.py runs/c2a_<S>

# 2. grade (388 células, 1356 execuções), commit b9c933b em diante; docs/fase-2/grade-limiar.json versionado
python scripts/sweep_2a.py --work runs/sweep_2a --checkpoints runs/sat --plan

# 3. varredura: primeiro 4 partes por rodízio (--shard i/4, em CPU; commit b9c933b; as células do seletor do satélite
#    dessa passagem foram refeitas), depois, com o commit 2ddc382, a redistribuição por --cells
python scripts/sweep_2a.py --work runs/sweep_2a --checkpoints runs/sat --run --shard <i>/4
python scripts/sweep_2a.py --work runs/sweep_2a --checkpoints runs/sat --run --cells <lista> --gpu-selectors laya --force   # lab3, lab5, lab6: células do seletor do satélite, em GPU
python scripts/sweep_2a.py --work runs/sweep_2a --checkpoints runs/sat --run --cells <lista>                                # lab0: células lexical e ce, em CPU, sem --gpu-selectors

# 4. junção: os relatórios de cada branch results/2026-11-28-2a-<host> numa árvore só, com o layout de grid.json
#    (nenhum relatório aparece em duas máquinas), grid.json na raiz
# 5. análise
PYTHONPATH=. py -3.11 scripts/confirm_2a.py <árvore>/grid.json --out-dir <saída> --confirmatory-rule truncate \
    --n-boot-confirmatory 50000 --n-boot-other 10000 --seed 20260915
```

Tempo da análise: 35 s.

## Máquinas e commits

| máquina | execuções que entraram | commits (relatórios) |
|---|---|---|
| lab0 | 469 | b9c933b (329), 2ddc382 (140) |
| lab3 | 183 | 2ddc382 (183) |
| lab5 | 479 | b9c933b (269), 2ddc382 (210) |
| lab6 | 225 | b9c933b (15), 2ddc382 (210) |

Os commits completos são `b9c933b419af17d33a793b6d270aa863a90d0032` e `2ddc38218168579310e1a500d5cdd14461d13198`. Nenhum é `+dirty`, nenhum falta e `fced622` não aparece. As execuções em `b9c933b` são as de B e F lexical, B e F `ce` e C, que o 2ddc382 não muda (ele só acrescenta `--gpu-selectors` e o registro de `selector_device`); nenhuma delas usa o seletor do satélite.

## Conferências

1. Cobertura: 1356 de 1356 execuções do grid têm relatório; nenhuma falta, nenhum relatório fora do grid.
2. Duplicatas entre máquinas: nenhum relatório está em duas máquinas (os de CPU anteriores do seletor do satélite estão nos `cpu_reference.tar.gz`), então não houve conteúdo divergente a resolver.
3. Dispositivo: as 386 execuções B e F com seletor `laya` têm `selector_device` = `cuda`; as outras 970 têm `cpu` (48, as de B com `ce`) ou o campo ausente (922). Nenhuma exceção.
4. `code_commit`: ver tabela; todos limpos e entre os esperados.
5. Registros `runs.*.jsonl`: 1512 registros (1356 execuções, 156 delas com um registro anterior da passagem por rodízio, em `b9c933b`, depois refeita), todos com `exit_code` 0. Cada execução da grade tem um registro na máquina do relatório, no mesmo commit e dispositivo do relatório; é esse que está em `runs_summary.jsonl`.
6. Controle de manipulação (seção 4) de `confirm_2a.py`: sem falha de instrumento e sem aviso em nenhum dos cinco corpora.

## Tempos por tipo de execução

Relógio e CPU, em segundos, das 1356 execuções (média por execução e total). Em CPU, o CPU de B é maior que o relógio porque o PyTorch usa várias threads.

| braço, seletor, dispositivo | execuções | relógio médio | relógio total | CPU médio | CPU total |
|---|---|---|---|---|---|
| B lexical (CPU) | 169 | 30,8 | 5203 | 176,5 | 29826 |
| B satélite (GPU) | 169 | 27,2 | 4596 | 28,8 | 4873 |
| B `ce` (CPU) | 50 | 25,6 | 1279 | 124,1 | 6207 |
| F lexical (CPU) | 217 | 0,3 | 64 | 0,2 | 43 |
| F satélite (GPU) | 217 | 22,7 | 4928 | 24,4 | 5293 |
| F `ce` (CPU) | 50 | 8,4 | 421 | 17,5 | 876 |
| C lexical | 217 | 7,0 | 1509 | 8,2 | 1773 |
| C satélite | 217 | 6,8 | 1469 | 8,0 | 1741 |
| C `ce` | 50 | 6,2 | 312 | 7,2 | 361 |

Total: 5,49 h de relógio e 14,16 h de CPU somando as execuções (não é o tempo de parede da rodada, que as quatro máquinas dividiram). Por máquina, relógio e CPU em horas: lab0 1,40 e 6,01; lab3 0,99 e 1,07; lab5 2,04 e 5,79; lab6 1,07 e 1,30.

## Resultado (resumo; o detalhe está em `confirm_2a.md`)

- Falhas de instrumento: nenhuma. Avisos: nenhum.
- Sinais estáveis (4 de 5 catálogos, ou o análogo de não inferioridade): 18 das 36 células confirmatórias (`fact_rr` 6 de 12, `contained_rr` 8 de 12, `fact_set_rr` 4 de 12).
- Curvas: nenhuma das 8 cruza zero pela banda (p de Holm de 0,7068 ou 1,0000 em todas). Há cruzamentos nas estimativas pontuais só em S0/satélite B − F (quatro, com intervalos abertos) e S2/satélite B − F (um, em log₂ r = 3,95, intervalo de 0,806 a acima da grade); ver a tabela no relatório.
- O seletor do satélite e o segmentador rodam em GPU nas células `laya` (decisão 0019, adendo): a comparação entre os dois seletores sob o mesmo segmentador está sujeita a essa diferença; a de B contra C e F dentro da célula não.
