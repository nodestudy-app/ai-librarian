# Fase 2: o corpus por modelo de linguagem, os braços em texto humano, o mmBERT, a factualidade e a curva de S3 com mais sementes

Estes são os relatórios da segunda rodada. Ela responde, nesta ordem, às cinco lacunas que o relatório da fase 1 deixou: o corpus escrito por modelo de linguagem (onde o S1 deveria deixar de saturar), os braços sobre texto humano (MultiHop-RAG e QASPER), o mmBERT-base como satélite ao lado do Laya, a factualidade da resposta de ponta a ponta e a curva de S3 com mais sementes e além de 64 artigos. Os números e a leitura deles estão em [`docs/resultados/2026-11-27-fase-2.md`](../../../docs/resultados/2026-11-27-fase-2.md).

## O banco de fatos

O corpus por modelo de linguagem usa o banco de [`experiment/banks/bank_v2_pt.json`](../../banks/bank_v2_pt.json): 44 tópicos do primeiro ano (cálculo, álgebra linear, probabilidade e estatística, micro e macroeconomia, finanças e contabilidade, física, química, biologia, computação e lógica), com 8 fatos cada. O banco embutido de seis tópicos se repete sob o escritor por modelo: num corpus de 40 documentos, 95 das 160 seções repetem tópico, fatos e estrutura de outra, a partir de 24 fatos distintos, e na temperatura 0 saem palavra por palavra, de modo que a página certa existe em outros arquivos. Com o banco novo, o mesmo corpus tira 201 fatos distintos de 38 tópicos, sem seção repetida. Cada fato passou por uma conferência independente antes do uso, e 24 foram corrigidos. Os corpora `tplv2_*` são o escritor template sobre o mesmo banco, para separar o efeito do escritor do efeito do banco.

## Os corpora por modelo de linguagem

`corpora/` guarda os quatro corpora como foram escritos (documentos, perguntas, esqueletos, unidades, rótulos do oracle, manifesto e relatório do filtro), porque o provedor não garante os mesmos bytes numa nova chamada (decisão 0010). O escritor é `glm-5p3-flash` com esforço de raciocínio baixo (o modelo não desliga o raciocínio) e o filtro é `deepseek-v4p1-flash` sem raciocínio, ambos pela API da Fireworks, compatível com a da OpenAI; a chave vem de uma variável de ambiente e não aparece em nenhum comando. `corpora/llm_L1/REVIEW.md` é o pacote de revisão do primeiro corpus de avaliação.

```bash
COMMON="--density mixed --pages 4 --language pt --multi-hop-rule unique-topics --bank experiment/banks/bank_v2_pt.json \
  --writer llm --writer-model accounts/fireworks/models/glm-5p3-flash --llm-effort low \
  --llm-base-url https://api.fireworks.ai/inference/v1 --llm-key-env FIREWORKS_API_KEY --llm-token-field max_tokens \
  --filter-model accounts/fireworks/models/deepseek-v4p1-flash --filter-effort none --jobs 8"
python -m ai_librarian corpus --out runs/llm_L1    --n 40  --seed 20260915 $COMMON
python -m ai_librarian corpus --out runs/llm_dev   --n 40  --seed 202      $COMMON
python -m ai_librarian corpus --out runs/llm_L2    --n 40  --seed 20261121 $COMMON
python -m ai_librarian corpus --out runs/llm_train --n 200 --seed 101      $COMMON
for s in "L1 40 20260915" "L2 40 20261121" "dev 40 202" "train 200 101"; do set -- $s
  python -m ai_librarian corpus --out runs/tplv2_$1 --n $2 --seed $3 --density mixed --pages 4 --language pt \
    --multi-hop-rule unique-topics --bank experiment/banks/bank_v2_pt.json; done
python scripts/llm_review_packet.py runs/llm_L1 > runs/llm_L1/REVIEW.md
```

## E1 e a factualidade

Os provedores são os da fase 1, `EMB=st:sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2@e8f8c211226b894fcb81acc59f3b34ba3efd5f42` e `RER=ce:cross-encoder/mmarco-mMiniLMv2-L12-H384-v1@1427fd652930e4ba29e8149678df786c240d8825`. `e1/<corpus>/` é o seletor lexical; `e1_laya/<corpus>/` é o satélite sem ajuste como seletor de B e F, cada um sobre uma cópia do corpus, porque `arm --arm B` reescreve `budget_B.json` dentro dele. A factualidade lê os trechos que cada braço enviou; o modelo que responde e julga é `deepseek-v4p1-flash` sem raciocínio, com os prompts do filtro da decisão 0010, e as comparações reamostram documentos.

```bash
for c in tplv2_L1 llm_L1 tplv2_L2 llm_L2; do
  python scripts/run_e1.py runs/$c --out runs/e1_$c --passages runs/p_$c --context-model section --embedder $EMB --reranker $RER
  cp -R runs/$c runs/${c}_laya
  python scripts/run_e1.py runs/${c}_laya --selector laya --out runs/e1_laya_$c --passages runs/p_laya_$c \
    --context-model section --embedder $EMB --reranker $RER
  for v in "" _laya; do
    python scripts/run_factuality.py runs/${c}${v} --passages runs/p${v}_$c --out runs/fact${v}_$c \
      --model accounts/fireworks/models/deepseek-v4p1-flash --effort none --base-url https://api.fireworks.ai/inference/v1 \
      --key-env FIREWORKS_API_KEY --token-field max_tokens --workers 8
  done
done
```

## Os braços em texto humano

`humano/` são os itens de recuperação do MultiHop-RAG e do QASPER exportados como corpus (`anchors --out`), com as fronteiras do oracle sendo as seções que a release traz. No MultiHop-RAG as matérias não têm seções, então o oracle entrega a matéria inteira como unidade; `humano/multihop_rag_mmbert/` é o braço B com o mmBERT como segmentador (S0 por similaridade de embeddings e S1, os pontos de controle de `satelite/`), e F e C sob o orçamento que B gravou.

```bash
python -m ai_librarian anchors --name multihop_rag --out runs/h_multihop_rag
python -m ai_librarian anchors --name qasper --out runs/h_qasper
python scripts/run_e1.py runs/h_multihop_rag --out runs/e1_h_multihop_rag --context-model section --embedder $EMB --reranker $RER
python scripts/run_e1.py runs/h_qasper --out runs/e1_h_qasper --context-model section --embedder $EMB --reranker $RER
```

## O satélite: o mmBERT, o S1 no corpus por modelo de linguagem e a curva de S3

`satelite/` são os relatórios de `satellite eval` com `--save-scores` e os manifestos de cada ponto de controle. Os treinos rodaram em máquinas `performance-16x` (16 núcleos, sem GPU), uma por tarefa; o S0 refeito numa delas reproduziu o limiar, a temperatura, o ECE e o AUROC da fase 1 até a quarta casa. As amostras das âncoras são as da fase 1 (todo o WIKI-50, 40 artigos do Choi e 40 do QASPER, semente de amostragem 20260915), de modo que toda comparação com os relatórios de `../2026-11-20-ancoras-publicas/` é pareada por artigo. `MM="--encoder-from jhu-clsp/mmBERT-base --encoder-revision c5955035435e2bf121cde7f3c8863ef52ff35d82"`.

```bash
# o piso e o S1 no corpus por modelo de linguagem (e o mesmo com tplv2_ no lugar de llm_)
python -m ai_librarian satellite fit --signal s0 --question noul_same_en --dev runs/llm_dev --out runs/sat/laya_llm_s0 --download-laya
python -m ai_librarian satellite fit --signal s1 --dev runs/llm_dev --train runs/llm_train --max-docs 64 --like runs/sat/laya_llm_s0 --out runs/sat/laya_llm_s1
python -m ai_librarian satellite fit --signal s0 --scorer embedding $MM --dev runs/llm_dev --out runs/sat/mm_llm_s0 --download-laya
python -m ai_librarian satellite fit --signal s1 --dev runs/llm_dev --train runs/llm_train --max-docs 64 --like runs/sat/laya_llm_s0 $MM --out runs/sat/mm_llm_s1
python -m ai_librarian satellite label --model runs/sat/laya_llm_s0 --corpus runs/llm_train --out runs/sat/labels_llm.json
python -m ai_librarian satellite fit --signal s2 --dev runs/llm_dev --train runs/llm_train --max-docs 64 --labels runs/sat/labels_llm.json --like runs/sat/laya_llm_s0 --out runs/sat/laya_llm_s2
python -m ai_librarian satellite eval --model runs/sat/<modelo> --corpus runs/llm_L1 --save-scores --report <modelo>_llm_L1.json   # e llm_L2
# a curva de S3: N em 8, 16, 32, 64 e 128 artigos, sementes 20260915 (a da fase 1), 1 e 2; e o mmBERT em 32 e 64
python -m ai_librarian satellite fit --signal s3 --dev runs/dev --anchor wiki727k --anchor-limit N --anchor-dev-docs 20 \
    --like runs/sat/s0 --seed SEMENTE --out runs/sat/laya_s3_nN_seedSEMENTE --download-laya
python -m ai_librarian satellite eval --model runs/sat/<modelo> --anchor wiki50 --save-scores --report <modelo>_wiki50.json
python -m ai_librarian satellite eval --model runs/sat/<modelo> --anchor choi --anchor-limit 40 --save-scores --report <modelo>_choi.json
python -m ai_librarian satellite eval --model runs/sat/<modelo> --anchor qasper --anchor-limit 40 --save-scores --report <modelo>_qasper.json
python -m ai_librarian satellite compare --a <um>.json --b <outro>.json --metric auroc
```
