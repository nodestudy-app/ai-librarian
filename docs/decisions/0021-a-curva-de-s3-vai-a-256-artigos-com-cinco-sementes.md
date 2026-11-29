# 0021. A curva de S3 vai a 256 artigos com cinco sementes, e a semente entra no intervalo

Data: 2026-11-28. Fixa o desenho do item 2b.2 antes de rodar; não muda nada da fase 2a.

## Contexto

S3 é o satélite ajustado em fronteiras humanas de seção do Wiki-727K, como em Koshorek et al. (2018). A fase 1 mediu a curva de dados de S3 com 8, 16, 32 e 64 artigos, uma execução por ponto e a semente 20260915, e a decisão 0012 pedia 128 artigos e S1 contra S3 como a pergunta central de E2. Com 64 artigos, S3 superou S1 em AUROC por +0,04 no Choi e +0,03 no QASPER, longe dos +0,18 e +0,10 com 128 artigos que a 0012 registrou. Com uma execução por ponto, os intervalos só reamostram artigos e não dizem quanto a curva varia com o sorteio dos artigos de treino e com a inicialização.

## Decisão

1. **Grade.** S3 é ajustado com 8, 16, 32, 64, 128 e 256 artigos do `train` do Wiki-727K, cada tamanho com cinco sementes: 20260915, 20261211, 20261212, 20261213 e 20261214. São 30 ajustes. A semente move o sorteio dos artigos e a inicialização do ajuste ao mesmo tempo, como no código atual (`--seed`); para a mesma semente, os artigos de um tamanho menor são prefixo dos de um tamanho maior.
2. **O resto do ajuste é o da fase 1:** `--anchor-dev-docs 20`, `--like runs/sat/s0`, sem `--drop-special-lines` no treino. Essas duas perguntas abertas da 0011 ficam abertas e não mudam aqui, para a curva continuar comparável com a da fase 1.
3. **Avaliação.** Cada ajuste é avaliado em WIKI-50 (todos os artigos), no `test` do Wiki-727K e em 40 artigos do Choi e do QASPER (`--sample-seed` 20260915, fixo), com os mesmos artigos para todos os ajustes. S0 e S1 (os checkpoints da decisão 0018) são avaliados nas mesmas amostras. Métrica principal: AUROC; secundárias: F1 e o $P_k$ agregado.
4. **Comparações.** Por tamanho e âncora, S3 − S1 e S3 − S0 em AUROC, pareadas por artigo, com a média das cinco sementes. O intervalo é um bootstrap em dois níveis: cada reamostra sorteia, com reposição, as sementes e, dentro delas, os artigos de avaliação. O intervalo só por artigos de cada semente é gravado ao lado. A curva é lida contra os +0,18 e +0,10 da 0012 em 128 artigos. Não há regra de decisão confirmatória: é uma curva com intervalos.
5. **Ambiente.** O ajuste e a avaliação rodam em GPU (A4000, bf16 por autocast) nas máquinas lab3, lab5 e lab6. Os relatórios gravam o dispositivo. S0 e S1 são avaliados no mesmo dispositivo que S3, para que as diferenças não misturem CPU e GPU.
6. **Dados.** Os arquivos públicos do Wiki-727K e do WIKI-50 (pasta indicada no repositório de Koshorek), do Choi e do QASPER são baixados uma vez em cada máquina, com os hashes conferidos contra os de `eval/anchors/README.md`, e reduzidos à amostra determinística de `scripts/koshorek_subset.py`. Nenhum dado entra no repositório.

## Consequências

A curva passa a ter variação por semente e vai além do ponto de 128 artigos que a 0012 pedia. O ajuste em GPU torna os checkpoints de S3 diferentes dos de CPU; como S0 e S1 também são avaliados em GPU, as comparações são todas no mesmo dispositivo. A fase 1 mediu a curva em CPU, e a comparação com ela é por ordem de grandeza.

## O que esta decisão não resolve

S1 é um checkpoint só, então a variação por semente está só do lado de S3. O efeito do sorteio dos artigos e o da inicialização não são separados. As perguntas da 0011 (linhas especiais no treino, número de artigos de dev) continuam abertas.

## Adendo de 2026-11-28: o que rodou de diferente e o checkpoint da 2b.3

1. **Wiki-727K com 200 artigos.** A avaliação no `test` do Wiki-727K usou `--anchor-limit 200` (amostra fixa, `--sample-seed` 20260915), e não os 1.459 artigos da amostra de `scripts/koshorek_subset.py`, para caber no tempo. As outras três âncoras rodaram como no item 3.
2. **Dispositivo de S0 e S1.** Os relatórios de S0 e S1 gravam o dispositivo do ajuste (CPU, decisão 0018), e não o da avaliação; a avaliação rodou com a GPU visível nas três máquinas, e os escores de S0 e S1 são idênticos entre elas.
3. **Checkpoint de S3 para a 2b.3.** A 2b.3 usa S3 com 256 artigos e a semente 20261214: entre as cinco sementes de 256 artigos, é a de menor soma de distâncias absolutas à média das cinco em AUROC nas quatro âncoras (0,033; a 20261213 fica em 0,034). A escolha foi feita olhando só a curva de S3, antes de qualquer execução da 2b.3.
