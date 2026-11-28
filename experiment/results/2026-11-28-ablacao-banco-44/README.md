# Ablação: as células confirmatórias da 2a sobre o banco de 44 tópicos, 2026-11-28

Exploratório, sem pré-registro e sem mudar o protocolo da 2a. A pergunta: a leitura confirmatória da 2a (feita sobre o banco embutido de 6 tópicos, em que a mesma página se repete entre documentos) se mantém quando os fatos vêm do banco de 44 tópicos do PR #3 (`experiment/banks/bank_v2_pt.json` do branch `fase-2`, commit `c4fd1c1`, sha256 do arquivo em `lab0/bank.sha`)?

Siglas: B (segmentação por tópico com o satélite), C (chunks fixos no orçamento de B), F (a página como unidade, mesmo seletor e orçamento de B), S0 (satélite sem ajuste), S2 (auto-destilação de S0), oracle (as fronteiras do gerador).

## Comandos

Código: commit `a9bac25` do branch de trabalho. Em cada máquina (driver com os passos abaixo):

```bash
git show origin/fase-2:experiment/banks/bank_v2_pt.json > runs/bank44_kaua.json
for S in 20261201 20261202 20261203 20261204 20261205; do
  python -m ai_librarian corpus --out runs/c44_$S --n 40 --seed $S --density mixed --pages 4 --bank runs/bank44_kaua.json
  python scripts/multi_hop_labels.py runs/c44_$S
done
python scripts/sweep_2a.py --work runs/abl44 --checkpoints runs/sat --corpora runs/c44_20261201,...,runs/c44_20261205 \
  --catalogue-200 "" --blocks granularity --confirm-rules truncate --run --cells <lista> [--gpu-selectors laya]
```

As 30 células são as confirmatórias da 2a no limiar próprio do checkpoint: {oracle, S0, S2} × {lexical, satélite}, sob `truncate`, nas mesmas cinco sementes da 2a. Seletor lexical na lab0 (CPU, como na 2a); seletor do satélite em GPU: oracle e S0 na lab7 (RTX 4090), S2 na lab6 (A4000). A lab7 tem o mesmo S0 da lab0 (limiar 0,5658) e uma S2 diferente (0,5388), por isso S2 rodou na lab6 (0,4616, a da 2a). A lab0 começou algumas células do satélite em CPU antes da troca; esses relatórios ficam no pacote da lab0 e não entram na análise (a junção usa os da lab7 e da lab6).

Análise: `python analise.py <árvore juntada> <saída>`: B − C e B − F por pergunta, agregados nos cinco corpora, intervalo de 95% por bootstrap de documentos estratificado por corpus (10.000 reamostras, semente 20260915). Saída em `ablacao_44.json`, com o valor de cada corpus. 1.546 perguntas factuais e 81 multi-hop no total.

## Resultado

`fact_rr`, perguntas factuais (B − C, não inferioridade com δ = 0,05 como na 2a):

| segmentação × seletor | 6 tópicos (2a) B − C | 44 tópicos B − C | 6 tópicos (2a) B − F | 44 tópicos B − F |
|---|---|---|---|---|
| oracle × satélite | 0,000 | −0,081 [−0,094; −0,068] | +0,019 | +0,028 [+0,013; +0,044] |
| S0 × satélite | −0,020 | −0,206 [−0,227; −0,185] | −0,000 | −0,094 [−0,120; −0,068] |
| S2 × satélite | −0,020 | −0,211 [−0,234; −0,188] | −0,001 | −0,098 [−0,123; −0,072] |
| oracle × lexical | −0,255 | −0,241 [−0,266; −0,216] | +0,161 | +0,177 [+0,153; +0,202] |
| S0 × lexical | −0,079 | −0,377 [−0,400; −0,354] | +0,408 | +0,080 [+0,049; +0,113] |
| S2 × lexical | −0,150 | −0,398 [−0,420; −0,375] | +0,314 | +0,048 [+0,018; +0,078] |

`fact_set_rr`, perguntas multi-hop:

| segmentação × seletor | 6 tópicos (2a) B − C | 44 tópicos B − C | 44 tópicos B − F |
|---|---|---|---|
| oracle × satélite | +0,124 | +0,034 [−0,004; +0,074] | +0,061 [+0,033; +0,092] |
| S0 × satélite | +0,071 | +0,042 [−0,026; +0,112] | +0,075 [+0,013; +0,138] |
| S2 × satélite | +0,078 | +0,006 [−0,066; +0,078] | +0,032 [−0,031; +0,097] |
| oracle × lexical | | +0,053 [+0,013; +0,094] | +0,057 [+0,037; +0,078] |
| S0 × lexical | | −0,049 [−0,106; +0,009] | −0,031 [−0,071; +0,011] |
| S2 × lexical | | −0,014 [−0,081; +0,051] | −0,002 [−0,042; +0,040] |

## Leitura

1. **A não inferioridade de B contra C nas factuais não se mantém.** Com 44 tópicos, B fica atrás de C em todas as seis células, de −0,08 a −0,40, e nenhuma passa na margem de 0,05; com o seletor do satélite, a perda vai de 0,02 para cerca de 0,21 sob S0 e S2.
2. **Com o seletor do satélite, B fica atrás de F** sob S0 e S2 (−0,09 e −0,10); só sob o oracle B supera F (+0,028).
3. **A vantagem de B sobre C nas multi-hop encolhe e não se distingue de zero com o seletor do satélite** (+0,034, +0,042 e +0,006, todos os intervalos cruzam zero); a única célula multi-hop com B acima de C e intervalo fora de zero é oracle × lexical (+0,053). São 81 perguntas multi-hop nos cinco corpora, e os valores por corpus variam muito.
4. A direção bate com o PR #3 (um corpus template de 44 tópicos por semente, B − C multi-hop de +0,072 e +0,028 com o seletor do satélite); com cinco corpora, os intervalos da ablação incluem zero.

Limites: um só banco de 44 tópicos e um só escritor (template); o seletor do satélite rodou em duas GPUs diferentes (RTX 4090 para oracle e S0, A4000 para S2); S0 e S2 são os checkpoints da decisão 0018, ajustados no corpus de 6 tópicos.
