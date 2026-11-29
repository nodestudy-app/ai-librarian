# Factualidade das respostas: desenho do protocolo (item 2b.5)

Data: 2026-11-27. Documento de desenho, não decisão. Nada aqui rodou: nenhuma chamada de API, nenhum braço refeito. Os números de recuperação citados são dos relatórios gravados em `experiment/results/2026-11-27-*`, e as contagens de chamadas e tokens são estimativas feitas a partir deles.

## A pergunta

Hoje o repositório só mede recuperação. `fact_rr` (o inverso da posição do primeiro trecho que carrega a frase do fato, decisão 0016) diz onde o fato ficou no ranking; `fact_hit` (1 quando algum trecho enviado carrega o fato) diz se ele chegou. A decisão 0013 deixou registrado o ponto cego: conter a página não é ter a resposta, e um trecho de quatro páginas pode conter a certa e diluí-la. A pergunta deste item é se a posição melhor vira resposta melhor, isto é, se um gerador que lê só o que o braço envia responde certo com mais frequência quando o fato vem mais acima, ou se basta o fato chegar.

Siglas dos braços, como no resto do repositório: **A** (recuperação do estado da prática, chunks fixos com busca híbrida e rerank), **A+** (A com fusão de irmãos e vizinhos, que envia cerca de 2,6 vezes os tokens de A), **B** (o AI-Librarian: segmentação por tópico com o satélite e seletor sob orçamento), **C** (chunks fixos com `top_k` ajustado para caber no orçamento de B), **D** (embeddings contextuais), **F** (chunks fixos sob o mesmo seletor e o mesmo orçamento de B, que isola a unidade de recuperação). Os sinais do satélite: **S0** (sem ajuste), **S1** (supervisão exata do esqueleto sintético), **S2** (destilação de um professor; na fase 1, auto-destilação), **S3** (fronteiras de cabeçalho em texto humano).

O dado que molda o desenho. No primeiro corpus template, sob o oracle e o seletor lexical, `fact_hit` já está perto do teto em quase todos os braços, enquanto `fact_rr` separa muito:

| braço | tokens enviados (média) | `fact_rr` médio | `fact_hit` |
|---|---|---|---|
| A (estado da prática) | 236 | 0,883 | 0,923 |
| A+ (A com vizinhos fundidos) | 678 | 0,916 | 0,989 |
| B (satélite, orçamento) | 367 | 0,697 | 0,975 |
| C (chunks fixos no orçamento de B) | 335 | 0,870 | 0,926 |
| D (embeddings contextuais) | 248 | 0,903 | 0,954 |
| F (página como unidade, seletor de B) | 355 | 0,517 | 0,975 |

(Calculado das linhas de `experiment/results/2026-11-27-corpus-template/e1/*.json`, 285 perguntas, 40 documentos. Nos outros dois corpora o padrão é o mesmo.) Se a factualidade acompanhar `fact_hit`, B empata ou supera C e F nas respostas apesar de perder em posição para C; se acompanhar `fact_rr`, B perde para C. É essa a predição que o protocolo decide, e ela deve ser registrada antes da execução.

## O que já existe e o que falta

### O que existe

`scripts/run_factuality.py` já faz o caminho mínimo:

- lê, por braço, o texto que o braço enviou (`arm --passages <arquivo>.jsonl`, escrito por `_write_passages` em `ai_librarian/cli.py`), com `file`, `page` e `text` de cada trecho na ordem do ranking;
- monta o fragmento (`## arquivo, p. N` e o texto de cada trecho) e chama `_judge` de `ai_librarian/experiment/llm_writer.py`, que é o filtro de consistência da 0010: `ANSWER_PROMPT` (responder só pelo texto, ou `INSUFFICIENT`) e, se houve resposta, `VERDICT_PROMPT` (`ACCEPT`, `NOT_DEDUCIBLE`, `INCOMPLETE`, `CONTRADICTS`), contra o fato de referência (os dois fatos, numa multi-hop);
- pontua 1 só para `ACCEPT`; `INSUFFICIENT` e `UNPARSED` dão 0;
- compara B − A+ (com o teste de margem de 2 pontos da 0011), B − C e B − F por `paired_bootstrap`;
- grava `factuality.json` (modelo, semente, workload do corpus, commit, sha256 de cada arquivo de trechos, que é o mesmo que o relatório do braço grava), `factuality_rows.jsonl` e `factuality.md`;
- passa pelo cache em disco do `ChatModel` (temperatura 0, chave pelo endpoint, modelo e requisição exata);
- tem testes com um chat falso (`tests/test_run_factuality.py`): o texto de `--passages` bate com `got` do relatório do braço, a multi-hop leva os dois fatos, a margem e o sha256 são gravados, item sem trechos é recusado.

`scripts/llm_filter_control.py` é o molde dos controles negativos: refaz cada pergunta mantida com uma página que não é a esperada (outro tópico, ou o mesmo tópico sem o fato) e conta quantas o filtro ainda aceita. Na execução de teste da 0010 aceitou 0 de 26 e 0 de 17. Ele lê `filter_report.json`, que só o corpus por LLM tem.

`paired_bootstrap` em `ai_librarian/eval/analysis.py` já aceita `groups` (o documento de cada pergunta) e reamostra documentos, como a 0016 manda.

### O que falta

1. **Gerador e juiz são o mesmo modelo.** `run_factuality.py` tem um só `--model`, e `_judge(answerer, ...)` usa o mesmo `ChatModel` para responder e para julgar. O modelo julga a própria resposta, que é o viés que a 0010 evitou pondo o filtro em outra família que o writer. Falta separar `--generator-model` de `--judge-model` (e `_judge` aceitar dois modelos), gravando os dois no relatório.
2. **O intervalo reamostra perguntas.** `compare` chama `paired_bootstrap` sem `groups`. Falta passar o documento de cada item e gravar os dois intervalos (por documento em `low`/`high`, por pergunta ao lado), como `run_e1.py` e `record_comparisons.py` já fazem.
3. **Não há âncora determinística.** O relatório não junta, por item, `fact_rr`, `fact_hit` e `fact_coverage` do relatório do braço ao veredicto. Sem isso não há validação do juiz nem a relação posição → acerto.
4. **Não há controles.** Faltam o contexto ideal (as páginas esperadas), o contexto errado (página de outro tópico) e o contexto vazio (livro fechado), que calibram o juiz e medem o vazamento de conhecimento do próprio modelo.
5. **Tokens contados de outro modo.** O script grava `sent_words`; as decisões 0011, 0013 e 0016 leem `sent_tokens` do relatório do braço. Falta ler `sent_tokens` de lá, para que a compressão citada seja a mesma da recuperação.
6. **`UNPARSED` vira 0 em silêncio.** Falta refazer uma vez e, persistindo, separar a falha técnica do erro de resposta no relatório.
7. **Uso e versões não são gravados.** `ChatModel.usage` e `fingerprints` existem, mas `factuality.json` não os grava, nem `prompts_sha256()`. Falta, porque o corpus da 0010 já grava e o juiz é parte do resultado.
8. **Multi-hop entra misturada.** A média de `factuality` junta factuais e multi-hop. Falta reportar as duas separadas, como a recuperação faz (`fact_rr` contra `fact_set_rr`).
9. **Os trechos dos relatórios gravados não existem.** `scripts/run_e1.py` não passa `--passages`, e nenhuma pasta de `experiment/results/2026-11-27-*` tem os `.jsonl` de trechos. É preciso refazer os braços com `--passages` (sem API: provedores abertos e cache) e conferir que `got` de cada linha bate com o relatório gravado, para que a factualidade leia a mesma recuperação que o texto cita.
10. **Faltam as outras comparações.** Só B − A+, B − C e B − F, sob o oracle. Faltam B − D e as execuções de `e2_budget/` (B, C e F sob S0, S1 e S2) e `e1_laya/` (o satélite como seletor), se o usuário as quiser.
11. **Falta o pacote de revisão humana** da factualidade, no molde de `scripts/llm_review_packet.py`: pergunta, fato de referência, trechos, resposta, veredicto, sem o nome do braço.

## Gerador e juiz

**Papéis.** O gerador lê só o que o braço enviou, na ordem do ranking, e responde ou diz `INSUFFICIENT`; ele é o leitor do produto, e a posição e a diluição agem sobre ele. O juiz lê a pergunta, a resposta, o fato de referência e o mesmo fragmento, e dá o veredicto. O juiz não precisa ser bom gerador; precisa errar pouco e errar igual em todos os braços.

**Podem ser o mesmo provedor?** O mesmo endpoint, sim: provedor é transporte. O que importa é a família do modelo. Um modelo que julga texto escrito por ele mesmo tende a favorecê-lo (Panickssery et al., 2024, arXiv:2404.13076, a mesma referência da 0010), e o efeito acompanha a capacidade de reconhecer o próprio texto, que modelos da mesma família compartilham. Recomendação: gerador e juiz de famílias diferentes. O caminho natural é o juiz ser o modelo do filtro da 0012 (na execução de teste, `qwen3.8-flash`) e o gerador ser o gerador do experimento, que ainda não está fixado. Se o usuário quiser o mesmo modelo nos dois papéis (por custo ou chave), o desenho ainda funciona, mas então a validação do juiz (abaixo) tem de ser feita com respostas desse mesmo gerador e por braço, e o texto nomeia o viés como limitação.

**O nó da 0010.** A 0010 diz que, quando o gerador estiver fixado, o filtro roda de novo com ele. Se o filtro do corpus por LLM rodar com o gerador como respondente, as perguntas mantidas são exatamente as que esse gerador responde a partir das páginas esperadas. Isso é bom para a pergunta deste item (o teto de contexto ideal fica perto de 1, e a diferença entre braços vira recuperação e diluição), mas é uma seleção: o nível absoluto não generaliza para outro gerador. E, se o veredicto do filtro também for do gerador, a seleção das perguntas carrega o viés de autoavaliação. Recomendação: separar no filtro o respondente (pode ser o gerador) do juiz (outra família), como no `run_factuality.py`.

**Viés de autoavaliação e outros.** Além do favorecimento do próprio texto: o juiz lê o fragmento, e o fragmento de A+ tem o dobro do tamanho; a checagem "dedutível do texto" pode ficar mais frouxa ou mais rígida em textos longos. O juiz não fica cego ao braço por construção. A mitigação é medir o erro do juiz por braço na âncora determinística, e não só no total. A ordem não pesa no juiz (ele julga uma resposta por vez, não um par), mas pesa no gerador, e de propósito: os trechos vão na ordem do ranking, porque é isso que o produto entrega.

**Configuração.** A da 0010: temperatura 0, `reasoning_effort` no nome do modelo, `seed` quando o provedor honra, cache em disco como artefato citado. Modelos que pensam gastam tokens ocultos (a 0010 viu o Gemini gastar 476 de 500 tokens pensando), por isso o esforço deve ser o mais baixo que o provedor aceita e o uso real é gravado.

## Rubrica

Cada item recebe um rótulo, a partir do veredicto que já existe:

| rótulo | veredicto atual | o que significa | pontuação principal |
|---|---|---|---|
| correto | `ACCEPT` | responde por completo, concorda com o fato e se sustenta no texto enviado | 1 |
| parcial | `INCOMPLETE` | concorda com o fato mas deixa parte sem resposta (numa multi-hop, típico: um dos dois fatos) | 0 (0,5 na leitura de sensibilidade) |
| incorreto | `CONTRADICTS` | discorda do fato de referência | 0 |
| não sustentado | `NOT_DEDUCIBLE` | afirma o que o texto não diz; pode estar certo por conhecimento próprio do modelo | 0 |
| sem resposta | `INSUFFICIENT` | o gerador disse que o texto não basta | 0 |
| falha | `UNPARSED`, corte de tokens | erro técnico; refaz uma vez e, persistindo, sai da média e é contado à parte | — |

A pontuação principal continua binária e igual à de hoje (1 só para correto), porque é a que o teste de margem da 0011 lê. "Não sustentado" fica separado de "incorreto" no relatório: as perguntas do banco são de conhecimento geral (esperança, covariância, gases ideais), e um gerador pode acertar sem ler nada. Uma resposta certa que não vem do texto não é mérito da recuperação, então ela não pontua, mas o texto precisa saber quantas foram.

Uma limitação da rubrica atual: o veredicto mistura duas perguntas (concorda com o fato? se sustenta no texto?) numa palavra. Separar em dois eixos (correção contra o fato; sustentação pelo texto) pede um prompt novo, e então o juiz deixa de ser o filtro da 0010, como a 0012 prometeu. Isso é uma decisão (lista ao final). A recomendação é manter o prompt da 0010 na primeira execução e só abrir os dois eixos se a revisão humana mostrar `NOT_DEDUCIBLE` mal usado.

### A âncora determinística no corpus template

No corpus template cada fato é uma frase da página, palavra por palavra, e a 0016 já confere sua presença no texto sem diferença de caixa nem de espaços (`facts_carried` em `ai_librarian/eval/metrics.py`). Daí saem dois rótulos sem modelo nenhum:

- **contexto suficiente**: `fact_hit` = 1 nas factuais, `fact_coverage` = 1 nas multi-hop. É condição necessária para um "correto" sustentado. Com o rótulo em 0, todo `ACCEPT` é um aceite falso do juiz (ou o gerador usou o que sabe e o juiz não viu).
- **resposta com o fato**: a frase normalizada do fato aparece na resposta. É auxiliar e assimétrico: quando contexto suficiente e resposta com o fato valem 1, um veredicto diferente de `ACCEPT` é quase certamente erro do juiz; quando a resposta parafraseia, nada se conclui.

Uma ressalva que pesa muito: a pergunta do template é `Sobre {título}: {fato}` (`_ASK` em `ai_librarian/experiment/synthetic.py`), isto é, ela já contém o fato. Um gerador que ecoa a pergunta acerta sem ler o contexto. No template, portanto, o que separa acerto de eco é só a exigência de sustentação do veredicto, e é isso que o controle de contexto vazio mede. O template serve para validar o juiz e para a relação posição → acerto em condição controlada; ele não mede a qualidade da resposta a uma dúvida real, como o docstring do script já diz. A medição de verdade é no corpus por LLM, onde as perguntas vêm nas palavras de um estudante.

Num corpus de outro escritor (o corpus por LLM, os itens do MultiHop-RAG e do QASPER) as métricas de fato ficam de fora (0016) e o juiz decide. Ali a âncora é indireta: o juiz validado no template, os controles de contexto ideal, errado e vazio no próprio corpus, e a revisão humana.

## Como amarrar à recuperação

**Mesmos itens, mesmos trechos.** A factualidade lê exatamente o que o braço enviou: o arquivo de `--passages` de uma execução cujo relatório tem o mesmo sha256 (`passages.sha256`), com os mesmos `item_id` em todos os braços. Para os números já citados, os braços se refazem com `--passages` sobre o mesmo corpus, commit, provedores abertos e cache, e a factualidade só roda se `got` de cada linha bater com o relatório gravado; se não bater, a factualidade cita a execução nova, não a antiga.

**A leitura principal é a igual orçamento.** B contra C (mesma quantidade de tokens, unidade fixa) e B contra F (mesmo seletor e orçamento, só a unidade muda), como a 0011 e a 0013 mandam. C e F nunca enviam mais que B (0016), então nenhuma diferença a favor de B vem de mandar mais. B contra A+ é a leitura da qualidade tolerada, com o teste de margem de 2 pontos fixado na 0011, e se lê sempre com os tokens ao lado. B contra D fica como leitura de orçamentos diferentes, como em `e1.md`.

**Análise pareada por documento.** Para cada par de braços, a diferença de pontuação por pergunta, com o intervalo de 95% por reamostragem de documentos (`paired_bootstrap(..., groups=documento)`, semente 20260915, 10 mil reamostras), e o intervalo por pergunta gravado ao lado. Factuais e multi-hop separadas, e as três leituras (principal binária, sensibilidade com parcial 0,5, e "correto mesmo sem sustentação") ao lado.

**Da posição ao acerto.** Três cortes, todos sobre as mesmas linhas, no template (onde há `fact_rr`) e, no corpus por LLM, com `contained_rr` no lugar (a página esperada no trecho, 0013), sabendo que ali conter a página é um substituto mais fraco:

1. **Acerto por faixa de posição**, por braço: P(correto) com `fact_rr` em {1; 1/2; 1/3; ≤ 1/4; 0}. Se o acerto for plano entre 1 e 1/5 e cair só em 0, quem manda é `fact_hit`, e a posição não vira resposta melhor nesse orçamento.
2. **Dentro do item, entre braços**: entre as perguntas em que dois braços entregam o fato (`fact_hit` = 1 nos dois), a diferença de acerto contra a diferença de posição. Isso controla a dificuldade da pergunta, porque é a mesma pergunta.
3. **Decomposição da diferença**: quanto de B − C em factualidade vem dos itens em que só um dos dois entrega o fato (entrega) e quanto dos itens em que os dois entregam (posição e diluição, o ponto cego da 0013). A segunda parcela é a que nenhuma métrica de recuperação vê.

Com `fact_rr` igual, um trecho maior dilui mais; os tokens enviados por item entram como covariável descritiva no corte 2.

**O que é teste e o que é descrição.** O adendo da 0016 aprendeu isso do jeito caro: uma leitura escolhida depois de ver o resultado descreve, não testa. Antes da execução deve ficar registrado qual comparação é a regra de decisão (recomendação: B − C e B − F na pontuação principal, por documento), qual é a margem de B − A+ (os 2 pontos da 0011), e que os cortes de posição são descritivos.

## Validação do juiz

**No template, contra a âncora.** Um conjunto de validação sobre o primeiro corpus (`runs/c1`, 285 perguntas, 40 documentos), com quatro contextos por pergunta:

| contexto | rótulo esperado | o que mede |
|---|---|---|
| as páginas esperadas | correto | o teto: falso negativo do juiz e falha do gerador com contexto ideal |
| uma página de outro tópico (o modo `other-topic` de `llm_filter_control.py`, só factuais) | sem resposta ou não sustentado | aceite falso com contexto errado |
| vazio | sem resposta ou não sustentado | eco da pergunta e conhecimento próprio |
| o que cada braço enviou | correto se, e só se, contexto suficiente | o erro do juiz por braço, que é o que viesa a comparação |

Medidas: a matriz de confusão do juiz contra o rótulo determinístico, a taxa de aceite falso (com o rótulo em 0) e a de rejeição falsa (com contexto suficiente e resposta com o fato), cada uma com intervalo, total e por braço. Critério proposto, para o usuário fixar antes: aceite falso de no máximo 2% com limite superior abaixo de 5%; concordância de pelo menos 95% nos itens com contexto suficiente e resposta com o fato; diferença de erro do juiz entre os braços comparados abaixo de 2 pontos. Um juiz que falha aqui não serve para a margem de 2 pontos da 0011, que é do mesmo tamanho do erro dele.

**Revisão humana.** Os dois autores, como na 0010, revisam uma amostra às cegas para o braço e para o veredicto, com o pacote de revisão (item 11 da lista do que falta):

- no template, todo item em que o juiz discorda da âncora (deve ser pouco), para separar erro do juiz de erro do gerador;
- no corpus por LLM, cerca de 120 itens por língua, estratificados por braço e com sobreamostra dos veredictos diferentes de `ACCEPT`. Com 120 itens e acerto do juiz perto de 95%, o intervalo de 95% da concordância tem meia largura de cerca de 4 pontos (1,96 · √(0,95 · 0,05 / 120) ≈ 0,039). Medidas: kappa de Cohen entre os dois autores e entre o consenso deles e o juiz; acerto do juiz por braço. A sobreamostra é desfeita por pesos ao estimar o acerto total.

**Estabilidade.** Um provedor hospedado não é determinístico nem a temperatura 0 (0010). Opcional: julgar de novo 50 itens com um cache vazio separado, para medir a concordância do juiz consigo mesmo. É a única parte do desenho que pede repetir chamadas.

## Tamanho de amostra

A comparação é pareada e binária. A meia largura do intervalo de 95% da diferença é cerca de 1,96 · √(d · EP / n), com n perguntas, d a fração de pares discordantes (um braço acerta e o outro não) e EP o efeito do agrupamento por documento sobre a variância. A 0016 mediu intervalos de 1,4 a 1,9 vezes mais largos por documento do que por pergunta, isto é, EP de 2 a 3,6; uso 2,5.

| perguntas | d = 0,03 | d = 0,05 | d = 0,10 |
|---|---|---|---|
| 285 (primeiro corpus template) | ± 3,2 pontos | ± 4,1 | ± 5,8 |
| 798 (os três corpora template) | ± 1,9 | ± 2,5 | ± 3,5 |
| cerca de 560 (corpus por LLM, 40 documentos por língua, extrapolado da execução de teste: 35 perguntas mantidas em 5 documentos) | ± 2,3 | ± 2,9 | ± 4,1 |

Para meia largura de 2 pontos são precisas cerca de 9600 · d · EP perguntas: 720 com d = 0,03, 1200 com d = 0,05, 2400 com d = 0,10.

Duas consequências. A igual orçamento, B − C e B − F detectam diferenças de 4 a 6 pontos num corpus e de 2,5 a 3,5 com os três juntos; a diferença de `fact_hit` entre B e C no primeiro corpus é de 5 pontos, no limite do detectável num corpus só. E o teste de margem de B − A+ provavelmente termina inconclusivo, não rejeitado: se a factualidade acompanhar `fact_hit`, o ponto de B − A+ fica em −1,4 pontos no primeiro corpus (0,975 contra 0,989), −2,0 no segundo e +0,4 no terceiro, e para o limite inferior passar de −2 com o ponto em −1,4 o intervalo teria de ter meia largura de 0,6 ponto, o que nenhum tamanho de amostra daqui alcança. O texto deve dizer isso antes de rodar, e não depois.

A unidade efetiva são os 40 documentos de cada corpus. Mais perguntas no mesmo documento rendem menos do que mais documentos; se o usuário quiser estreitar o intervalo, a alavanca é gerar mais documentos, não mais perguntas.

## Estimativa de chamadas de API

Por braço e corpus, no pior caso, **2 chamadas por pergunta**: uma do gerador e uma do juiz; quando o gerador responde `INSUFFICIENT` o juiz não é chamado, então a conta real é menor. Separar gerador e juiz não muda o número de chamadas, só divide entre dois provedores. Os tokens de entrada saem dos tokens médios enviados por braço (o `approx_tokens` do repositório, palavras × 1,3, que pode errar em torno de 30% contra o tokenizador real) mais o envelope: cerca de 65 tokens de instrução do `ANSWER_PROMPT`, 170 do `VERDICT_PROMPT`, 30 da pergunta, 12 por cabeçalho de trecho, 60 da resposta e 35 do fato. Saída de cerca de 60 tokens por resposta e de 1 a 5 por veredicto, **sem contar raciocínio oculto**, que num modelo que pensa pode multiplicar a saída várias vezes.

**Corpus template** (n = 285, 252 e 261 nos três corpora):

| braço | chamadas, 1º corpus | entrada por pergunta (gerador + juiz) | entrada, 1º corpus | chamadas, três corpora | entrada, três corpora |
|---|---|---|---|---|---|
| A (estado da prática) | até 570 | ~390 + ~590 | ~280 mil | até 1596 | ~0,79 milhão |
| A+ (A com vizinhos fundidos) | até 570 | ~830 + ~1030 | ~530 mil | até 1596 | ~1,51 milhão |
| B (satélite, orçamento) | até 570 | ~520 + ~720 | ~350 mil | até 1596 | ~1,03 milhão |
| C (chunks fixos no orçamento de B) | até 570 | ~490 + ~690 | ~340 mil | até 1596 | ~0,98 milhão |
| D (embeddings contextuais) | até 570 | ~400 + ~600 | ~290 mil | até 1596 | ~0,80 milhão |
| F (página como unidade, seletor de B) | até 570 | ~510 + ~710 | ~350 mil | até 1596 | ~1,00 milhão |

Saída: cerca de 18 mil tokens por braço no primeiro corpus, 50 mil nos três (sem raciocínio). Os seis braços no primeiro corpus: até 3420 chamadas e ~2,1 milhões de tokens de entrada; nos três: até 9576 chamadas e ~6,1 milhões. As execuções de `e2_budget/` (B, C e F sob S0, S1 e S2) e de `e1_laya/` (B, C e F com o satélite como seletor) são mais 12 execuções de braço por corpus, até 570 chamadas cada no primeiro, com entradas menores sob S0 e S2 (cerca de 200 tokens enviados) e maiores com o seletor do satélite (cerca de 530).

**Validação do juiz no template** (primeiro corpus): contexto ideal até 570 chamadas, página de outro tópico até 454 (227 factuais; a maioria deve parar em `INSUFFICIENT`, uma chamada), vazio até 570 (idem). Até cerca de 1600 chamadas, com entradas pequenas (uma página do template tem por volta de 100 a 130 tokens): ~0,5 milhão de tokens de entrada no total.

**Corpus por LLM** (ainda não gerado; tudo aqui é extrapolação). Cerca de 280 perguntas por língua, logo até 560 chamadas por braço e língua, e até 1120 por braço nas duas línguas. As páginas do writer por LLM têm de 7 a 16 unidades por seção, contra quatro frases no template, então os tokens enviados devem ser de duas a três vezes maiores; supondo B, C e F perto de 800 a 1000 tokens e A+ perto de 1800 a 2000, a entrada fica em ~0,6 a 0,7 milhão por braço e língua para B, C e F e ~1,2 milhão para A+. Os controles de contexto ideal, errado e vazio custam mais cerca de 1500 chamadas por língua.

**O piloto recomendado**: B, C, F e A+ sob o oracle no primeiro corpus template (até 2280 chamadas, ~1,6 milhão de tokens de entrada) com a validação do juiz (até ~1600 chamadas, ~0,5 milhão). No total, até cerca de 3900 chamadas e 2,1 milhões de tokens de entrada, mais a saída e o raciocínio. Só depois dele vale estender aos outros corpora e braços.

## Ordem de trabalho

1. **Sem API.** As mudanças de código da lista do que falta (gerador e juiz separados, intervalo por documento, junção com `fact_rr`, `fact_hit` e `fact_coverage`, controles, `sent_tokens`, `UNPARSED`, uso e prompts no relatório, multi-hop separada, pacote de revisão), com testes de chat falso. Refazer os braços com `--passages` e conferir `got` contra os relatórios gravados.
2. **Registro.** Escrever a decisão que fixa gerador, juiz, regra de decisão, margem e critério de validação do juiz, antes de qualquer chamada.
3. **Piloto no template.** A validação do juiz e os quatro braços. Se o juiz não passar no critério, para e se troca o juiz ou o prompt, sem olhar a comparação dos braços.
4. **Extensão.** Os outros corpora template e, se o usuário quiser, `e2_budget` e `e1_laya`.
5. **Corpus por LLM.** Depende do que a 0012 deixou pendente (revisão manual, modelos do writer e do filtro, banco maior, 40 documentos por língua). Ali vão os controles no próprio corpus e a revisão humana.

## Riscos

- **Teto.** `fact_hit` já está entre 0,92 e 1,0 no template. Se o gerador acerta sempre que o fato chega, as diferenças entre braços são de poucos pontos e a amostra não as separa; o resultado provável é "a posição não muda a resposta nesse orçamento", que é um achado, mas precisa ser dito como hipótese antes.
- **A pergunta do template contém o fato.** O eco da pergunta passa por acerto se o juiz não cobrar sustentação. O controle de contexto vazio mede isso; sem ele o número do template não vale.
- **Conhecimento próprio.** Os fatos do banco são de livro-texto, e no corpus por LLM, onde a pergunta não traz o fato, o gerador pode acertar sem contexto. Mesmo controle, e o rótulo "não sustentado" separado.
- **Autoavaliação.** Gerador e juiz da mesma família inflam o acerto. Se o filtro do corpus por LLM rodar com o gerador como juiz, o viés entra também na seleção das perguntas.
- **Erro do juiz do mesmo tamanho da margem.** Um juiz com 3% de erro não sustenta uma margem de 2 pontos. O critério de validação tem de vir antes.
- **Erro do juiz diferente por braço.** A+ envia o dobro de texto; se o juiz errar mais em fragmentos longos, a comparação B − A+ fica viesada. Medido por braço na âncora.
- **Raciocínio oculto e cortes.** Um modelo que pensa pode bater no teto de 3000 tokens de `ANSWER_TOKENS`; o `ChatModel` então falha a chamada, e o braço com fragmento maior falha mais. Esforço mínimo e contagem das falhas por braço.
- **Não determinismo do provedor.** O que sustenta um número é o cache gravado com o relatório, não a regeneração (0010).
- **Trechos que não batem.** Se refazer os braços com `--passages` não reproduzir `got` dos relatórios de 2026-11-27, a factualidade cita outra execução de recuperação, e as duas tabelas do texto precisam dizer isso.
- **Multi-hop com pergunta vaga.** A multi-hop do template é `Relacione {a} e {b} no documento.`, e o veredicto cobra os dois fatos; `INCOMPLETE` deve dominar, e a leitura delas é fraca, com 25 a 58 itens por corpus.
- **Leitura escolhida depois.** O risco que a 0016 já registrou. A regra de decisão se fixa antes.

## O que o usuário decide

1. O gerador (modelo, esforço, provedor). É parte do resultado, sem padrão, como o writer na 0010.
2. O juiz, e se ele pode ser da mesma família que o gerador. Recomendação: outra família, de preferência o modelo do filtro.
3. Se o filtro do corpus por LLM roda de novo com o gerador (0010) e, nesse caso, com que juiz.
4. A rubrica: manter o veredicto da 0010 como está (recomendado na primeira execução) ou separar correção e sustentação num prompt novo.
5. A regra de decisão e a margem: B − C e B − F por documento como teste; B − A+ com 2 pontos como na 0011, sabendo que deve terminar inconclusivo; os cortes de posição como descrição.
6. O critério de validação do juiz (os números propostos acima ou outros) e o que fazer se ele falhar.
7. O escopo: só o piloto (quatro braços no primeiro corpus), os três corpora, os seis braços, e se entram `e2_budget` e `e1_laya`.
8. O tamanho da revisão humana e quem a faz.
9. Se aceita a contagem de chamadas da estimativa, incluindo o raciocínio oculto, que ela não conta.

## O que precisaria virar decisão nova (0018 em diante)

- **Gerador e juiz da factualidade**: modelos, famílias, esforço, provedores e a separação dos papéis no código (`_judge` com dois modelos; `--generator-model` e `--judge-model`).
- **O filtro do corpus por LLM depois de fixado o gerador**: quem responde e quem julga, e o que isso faz com a seleção das perguntas (completa a 0010).
- **A rubrica e o mapeamento dos veredictos**: os rótulos, a pontuação principal binária, a leitura com parcial 0,5, o tratamento de `UNPARSED` e, se for o caso, o prompt novo de dois eixos (o que muda a promessa da 0012 de usar o juiz da 0010).
- **A âncora e a validação do juiz**: os quatro contextos no template, as medidas, o critério de aprovação fixado antes e a revisão humana (tamanho, estratos, cegamento, kappa).
- **A regra de decisão da factualidade em E1**: as comparações que são teste (B − C e B − F por documento), a margem de B − A+ da 0011 e a declaração prévia de que ela provavelmente termina inconclusiva; os cortes de posição como descrição.
- **A amarração aos relatórios de recuperação**: refazer os braços com `--passages`, a exigência de `got` igual ao relatório gravado e o que o texto faz se não bater.
- **O escopo e o orçamento de chamadas**: piloto, corpora, braços, `e2_budget` e `e1_laya`, e o teto de chamadas e tokens.
- **O controle de conhecimento próprio**: o contexto vazio como condição obrigatória e o rótulo "não sustentado" como número publicado ao lado da factualidade.
