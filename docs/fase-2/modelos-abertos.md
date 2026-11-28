# Modelos de pesos abertos para substituir as APIs pagas (lab)

Data: 2026-11-28 (data de consulta de todas as fontes). Documento de pesquisa, não decisão. Nada rodou: nenhuma chamada de API, nenhum peso baixado, nenhuma máquina usada. Tudo o que vem de "estimativa" abaixo é conta feita a partir de largura de banda e de números de terceiros, não medição; a primeira coisa a fazer em cada máquina é medir (`vllm bench serve`). Nenhum dado do projeto foi enviado às buscas.

## Resumo

Famílias com peso aberto, licença permissiva e português declarado que cabem no hardware: **Qwen3.8** (Alibaba), **Gemma 4** (Google) e **Ministral 3** (Mistral). São três famílias, o que permite cumprir as duas restrições de família da 0010 e do desenho da 2b.5.

| Tarefa | Principal | Alternativa |
|---|---|---|
| 1. Escritor do corpus | Gemma 4 31B-it, 4 bits, lab7 | Ministral 3 14B Instruct, 4 bits, A4000 (lab0/3/5/6 em paralelo) |
| 2. Filtro de consistência | Qwen3.8-27B, 4 bits, lab7 | Ministral 3 14B Instruct, 4 bits, A4000 |
| 3. Gerador da factualidade | Qwen3.8-27B, 4 bits, lab7 | Gemma 4 31B-it, 4 bits, lab7 |
| 4. Juiz da factualidade | Gemma 4 31B-it, 4 bits, lab7 | Ministral 3 14B Instruct, 4 bits, A4000 |
| 5. Modelo de contexto do braço D | Ministral 3 8B Instruct (FP8 oficial), A4000 | Qwen3.5-9B, A4000 |

Famílias: escritor Google, filtro Alibaba (diferentes); gerador Alibaba, juiz Google (diferentes). A alternativa de cada tarefa também respeita o par: se o escritor passar a ser Ministral (Mistral), o filtro principal (Qwen) continua diferente; se o gerador passar a ser Gemma, o juiz alternativo (Ministral) continua diferente. O que não vale: trocar só um lado e deixar os dois na mesma família (por exemplo, escritor Qwen com filtro Qwen).

Dois fatos de hardware mandam em tudo:

1. **Nenhum modelo de 27 a 31 B cabe em 24 GB em FP8 (o FP8 oficial do Qwen3.8-27B tem cerca de 28 GB).** Na lab7 (4090, 24 GB) só roda em 4 bits, e o checkpoint de 4 bits é de terceiros, não do fabricante (ver riscos). A lab8 (2 × 4090) permitiria FP8 com tensor parallel, mas está ocupada, e as duas placas dela seriam mais úteis como duas réplicas de 4 bits.
2. **A A4000 (16 GB, Ampere, sem FP8 nativo) não comporta 27 B nem 31 B.** Ali cabem modelos de 8 a 14 B. vLLM roda FP8 só de pesos em Ampere via Marlin (documentado na receita do Qwen3.8 para MXFP4 "W4A16 via Marlin elsewhere"; para FP8 em Ampere, a confirmar na máquina).

A lab7 é a única máquina com os modelos de 27 a 31 B. Escritor, filtro, gerador e juiz são, portanto, fases sequenciais nela (um modelo carregado por vez, com troca de uns minutos), ou então o filtro e o juiz vão para as quatro A4000 com Ministral (alternativas), em paralelo.

## Premissas de volume (não estão nos documentos; são conta minha)

- Escritor: 80 documentos, cerca de 320 seções (4 por documento, 0010). 160 mil tokens de entrada e 300 mil de saída dão em média cerca de 500 de entrada e cerca de 940 de saída por chamada, ou seja contexto por chamada abaixo de 2 mil tokens. Pode haver chamadas a mais pela segunda tentativa da estrutura (0010); somei 10% no pior caso.
- Filtro: 1,7 milhão de tokens de entrada e 30 mil de saída. A saída é curta (resposta e veredicto), a entrada é de páginas do tópico repetidas a cada pergunta. É trabalho dominado por prefill, com prefixo repetido (instrução + página), que o prefix caching do vLLM reaproveita; não contei esse ganho.
- Contexto útil necessário em todas as tarefas: abaixo de 16 mil tokens por chamada (filtro e gerador leem de 1 a 4 páginas; o prompt de contexto do D tem 8000 caracteres, cerca de 2 mil tokens). Por isso o contexto de 256 mil dos modelos não importa; o que importa é o que sobra de KV cache depois dos pesos. Recomendo `--max-model-len 16384` em todos.

## Tabela por tarefa

Legenda: "Q4" = checkpoint de 4 bits (AWQ/GPTQ W4A16) de terceiros, a fixar por revisão. VRAM = pesos + KV + ativações, **estimada** a partir de relatos de terceiros; não medida.

### 1. Escritor do corpus (hoje gemini-3.8-flash)

| | Principal | Alternativa |
|---|---|---|
| Modelo | `google/gemma-4-31B-it`, denso, 31 B | `mistralai/Ministral-3-14B-Instruct-2512`, denso, 14 B (13,5 B de texto) |
| Quantização | Q4 de terceiros (cyankiwi AWQ 4 bits, ou outro) | Q4 de terceiros (o oficial é FP8, 14 GB de pesos, que não deixa KV na A4000) |
| VRAM estimada | 18 a 20 GB de pesos; total 21 a 23 GB com `--max-model-len 8192`, KV em fp8, imagens desligadas. Folga pequena | 8 a 10 GB de pesos; total 11 a 13 GB |
| Contexto máximo útil | 8 a 16 mil (a chamada usa menos de 2 mil) | 16 mil |
| Máquina | lab7 | lab0, lab3, lab5, lab6 (uma réplica em cada) |
| Licença | Apache 2.0 pelo cartão do modelo e pelo anúncio do Google; permite pesquisa e publicação. O cartão remete a uma página de licença do Gemma 4 que não li (ver riscos) | Apache 2.0, uso comercial e não comercial |
| Português | Treinado em mais de 140 idiomas, 35+ com suporte "pronto para uso"; o português não é nomeado no cartão e não achei benchmark de português do Gemma 4. Para o Gemma 3 27B, um relatório de português europeu (AMALIA) o põe como melhor aberto: indício indireto | Português na lista oficial do cartão; sem benchmark de português encontrado |
| vLLM | Sim, receita oficial; exige vLLM 0.25.0 ou mais novo | Sim, vLLM 0.12.0 ou mais novo, com `--tokenizer_mode mistral --config_format mistral --load_format mistral` |
| Determinismo | Temperatura 0 e `seed` aceitos; ver seção de determinismo | Idem; o cartão recomenda temperatura abaixo de 0,1 |
| Raciocínio | Desligado por padrão (o modo de pensar liga com `<\|think\|>` no prompt de sistema) | Variante Instruct, sem raciocínio |

Observações. O escritor atual é Gemini; o Gemma 4 é do mesmo fabricante e é o aberto mais próximo, o que ajuda a manter o estilo do corpus de teste da 0010, mas um escritor diferente muda o corpus de qualquer modo (a 0010 já diz que o modelo é parte do corpus). Se o 31B não couber com folga, a saída dentro da mesma família é `gemma-4-26B-A4B-it` (MoE, 26 B total e 3,8 B ativos, 15 a 17 GB em 4 bits, bem mais rápido, qualidade um pouco menor): continua Google, então o filtro continua Qwen e a restrição vale. O escritor é a tarefa mais sensível a modelo pequeno ("não inventar proposições novas" com 500 palavras): a alternativa de 14 B em 4 bits é a que mais precisa de revisão manual.

### 2. Filtro de consistência (hoje qwen3.8-flash)

| | Principal | Alternativa |
|---|---|---|
| Modelo | `Qwen/Qwen3.8-27B`, denso, 27 B (28 B com o codificador de visão), arquitetura híbrida com atenção linear (herdada da série 3.5) | `Ministral-3-14B-Instruct-2512` |
| Quantização | Q4 de terceiros (AWQ 4 bits; há várias no Hub). Cerca de 17 GB de pesos segundo a Tom's Hardware | Q4 de terceiros |
| VRAM estimada | 17 GB de pesos mais KV; total 20 a 22 GB com 16 mil de contexto, `--kv-cache-dtype fp8`, `--language-model-only`, `--max-num-seqs 8` (esses dois últimos flags aparecem na receita do vLLM como ganhos de KV na 5090; na 4090 é extrapolação) | 11 a 13 GB |
| Contexto máximo útil | 16 mil (a leitura é de 1 a 4 páginas) | 16 mil |
| Máquina | lab7 | lab0, lab3, lab5, lab6 em paralelo |
| Licença | Apache 2.0 (cartão); permite pesquisa e publicação | Apache 2.0 |
| Português | A página do Qwen3.5 declara 201 línguas e dialetos; português não é nomeado nem no cartão nem no README. Sem benchmark de português | Português listado no cartão |
| vLLM | Sim, 0.17.0 ou mais novo, transformers 5.8.0 ou mais novo, `--reasoning-parser qwen3` | Sim, como acima |
| Determinismo | Temperatura 0 e `seed` aceitos. O cartão recomenda temperatura 0,7 sem pensar, e 1,0 pensando; com 0 a resposta curta do filtro não deve sofrer, mas a repetição em modo greedy é um risco conhecido do Qwen e deve ser conferida na revisão | Idem |
| Raciocínio | Ligado por padrão. Desligar com `chat_template_kwargs {"enable_thinking": false}`, ver riscos | Sem raciocínio |

Observação: é a tarefa de menor risco de qualidade (resposta curta, texto na frente), então também é a melhor candidata a ir para as A4000 se a lab7 for gargalo, aceitando que a rejeição do filtro mede o modelo menor. Pela 0010 e pelo desenho da 2b.5, o filtro final deve rodar com o gerador como respondente: com o Qwen3.8-27B nos dois papéis isso sai de graça.

### 3. Gerador da factualidade (2b.5)

| | Principal | Alternativa |
|---|---|---|
| Modelo | `Qwen/Qwen3.8-27B` (o mesmo do filtro, o que resolve o "nó" da 0010) | `google/gemma-4-31B-it` |
| Quantização, VRAM, máquina | como na tarefa 2 (Q4, 20 a 22 GB, lab7) | como na tarefa 1 (Q4, 21 a 23 GB, lab7) |
| Contexto máximo útil | 16 mil. Os trechos enviados vão de cerca de 800 tokens (B, C, F) a cerca de 2,6 vezes isso (A+); no corpus por LLM de 2 a 3 vezes mais. Cabe em 8 mil com folga | 16 mil |
| Licença, português, vLLM | iguais às da tarefa 2 | iguais às da tarefa 1 |
| Determinismo | Temperatura 0, `seed`; cache em disco como artefato (0010) | Idem |

Se o gerador for o Qwen, o juiz tem de ser Gemma ou Mistral; se for o Gemma, o juiz tem de ser Qwen ou Mistral.

### 4. Juiz da factualidade

| | Principal | Alternativa |
|---|---|---|
| Modelo | `google/gemma-4-31B-it` (Google, diferente do gerador Qwen) | `Ministral-3-14B-Instruct-2512` (Mistral, diferente de Qwen e de Gemma) |
| Quantização, VRAM, máquina | Q4, 21 a 23 GB, lab7 (depois do gerador, não junto) | Q4, 11 a 13 GB, A4000 |
| Contexto máximo útil | 16 mil: pergunta, resposta, fato e o mesmo fragmento do gerador | 16 mil |
| Licença, português, vLLM | iguais às da tarefa 1 | iguais |
| Determinismo | Temperatura 0; rubrica em uma palavra (`ACCEPT`/`INCOMPLETE`/...), saída de poucos tokens, então o corte por tamanho quase não ocorre | Idem |

Por que Gemma e não Mistral como principal: o juiz "precisa errar pouco e errar igual em todos os braços" (desenho), e o 31B é o mais capaz fora do Qwen. O viés de autopreferência é sobre o texto julgado, que é a resposta do gerador (Qwen), não as páginas do corpus (escritas pelo Gemma); mesmo assim o juiz Gemma lê páginas escritas por Gemma, e o controle de página errada e de contexto vazio do desenho deve ser lido também por esse ângulo. O Ministral serve de terceira família para conferir uma amostra do juiz (por exemplo as 120 perguntas de validação) e dizer se a taxa de aceite falso muda com a família do juiz. Rubrica em português e em inglês: nenhum dos dois foi testado; o prompt da 0010 é o ponto de partida.

### 5. Modelo de contexto do braço D (Contextual Retrieval)

| | Principal | Alternativa |
|---|---|---|
| Modelo | `mistralai/Ministral-3-8B-Instruct-2512`, 8,4 B de texto | `Qwen/Qwen3.5-9B`, 9 B, atenção linear híbrida |
| Quantização | FP8 oficial (BF16 e F8_E4M3 no cartão), "12 GB de VRAM em FP8" pelo cartão | BF16 (cerca de 18 GB, não cabe na A4000) ou Q4 de terceiros; ou FP8 dinâmico do vLLM (`--quantization fp8`) |
| VRAM estimada | 9 a 12 GB; folga de KV suficiente na A4000 de 16 GB | 6 a 8 GB em 4 bits |
| Contexto máximo útil | 4 mil (o prompt do D tem 8000 caracteres do documento mais o chunk e pede uma frase) | 4 mil |
| Máquina | qualquer A4000 (lab0, lab3, lab5, lab6); também a lab7 se livre | idem |
| Licença | Apache 2.0 | Apache 2.0 |
| Português | Listado no cartão | Não lido o suficiente; a série declara 201 línguas |
| vLLM | 0.12.0 ou mais novo, flags `mistral`, endpoint `/v1/chat/completions` compatível com a OpenAI | O cartão pede o nightly do vLLM em vez de um release; verificar na versão instalada no lab |
| Determinismo | Temperatura 0 e `seed` aceitos | Idem; desligar o pensamento com `enable_thinking: false` |

Observação: o D não tem restrição de família, e a tarefa é "uma frase por chunk" (saída de 30 a 60 tokens), o que dispensa um modelo grande. A saída do D é parte do índice do braço D, então o modelo e a revisão entram no relatório (decisão 0009, item 3). O prompt manda os primeiros 8000 caracteres como "o documento" e desiste acima de 400 chunks por chamada, então o volume de entrada por chunk é de cerca de 2 mil tokens iguais entre chunks do mesmo envio: caso ideal para prefix caching.

## Vazão e tempo do corpus de 80 documentos (estimativas)

Método: decodificação limitada por largura de banda (4090: 1008 GB/s; A4000: 448 GB/s), com os pontos de apoio de terceiros abaixo, e prefill limitado por cálculo. Faixas, não pontos. Nenhuma foi medida neste projeto.

Pontos de apoio encontrados (todos de terceiros, nenhum na máquina do lab):
- Qwen3.8-27B em AWQ 4 bits na RTX 3090 (24 GB, mesma classe de banda que a 4090) com vLLM: cerca de 41 tok/s com uma requisição e cerca de 136 tok/s agregados com 4 simultâneas (cartão de um checkpoint de terceiros).
- Gemma 4 31B em 4 bits na RTX 4090: cerca de 28 a 35 tok/s curto, e cerca de 7 a 8 tok/s quando o KV vaza para a RAM (artigo de blog, motor provavelmente Ollama/llama.cpp, não vLLM).
- Gemma 4 26B A4B em 4 bits na RTX 4090: cerca de 149 tok/s (Ollama; vLLM não encontrado). Há também um relato de um issue do vLLM com o Gemma 4 E4B a cerca de 9 tok/s na 4090 por fallback de atenção Triton, o que é um risco para a 4090.

| Tarefa e modelo | Máquina | Decodificação por requisição | Decodificação agregada (8 a 16 simultâneas) | Prefill |
|---|---|---|---|---|
| Escritor, Gemma 4 31B Q4 | lab7 | 28 a 40 tok/s | 120 a 250 tok/s | 1,2 a 2,5 mil tok/s |
| Filtro e gerador, Qwen3.8-27B Q4 | lab7 | 40 a 55 tok/s | 150 a 300 tok/s | 1,2 a 2,5 mil tok/s |
| Juiz, Gemma 4 31B Q4 | lab7 | 28 a 40 tok/s | 120 a 250 tok/s | 1,2 a 2,5 mil tok/s |
| Alternativa, Ministral 14B Q4 | cada A4000 | 20 a 30 tok/s | 80 a 120 tok/s | 0,7 a 1,2 mil tok/s |
| Contexto do D, Ministral 8B FP8 | cada A4000 | 30 a 40 tok/s | 120 a 200 tok/s | 1,0 a 2,0 mil tok/s |

Tempo do corpus de 80 documentos:

| Etapa | Conta | Lab7 sozinha (principal) | Quatro A4000 em paralelo (alternativa) |
|---|---|---|---|
| Escritor: 300 mil de saída, 160 mil de entrada | saída a 120 a 250 tok/s agregados, mais 1 a 3 min de prefill | 20 a 45 min; com 10% de segundas tentativas e perguntas, 30 a 60 min | 4 × 80 a 120 = 320 a 480 tok/s: cerca de 11 a 16 min |
| Filtro: 1,7 milhão de entrada, 30 mil de saída | prefill a 1,2 a 2,5 mil tok/s: 11 a 24 min; saída 2 a 4 min | 15 a 30 min sem prefix caching (menos com) | 4 × 0,7 a 1,2 mil tok/s: 7 a 10 min |
| Troca de modelo na lab7 | carregar 17 a 20 GB do disco | 3 a 10 min por troca | zero |
| **Total** | | **cerca de 1 a 1,7 h** (principal, sequencial na lab7) | **cerca de 20 a 30 min** |

O corpus inteiro é pequeno para qualquer uma das duas rotas; a lab7 sozinha termina em uma tarde mesmo no pior caso. A diferença é qual escritor e qual filtro entram no corpus, não o tempo. Para a 2b.5 o custo é maior: cerca de 3,9 mil chamadas e 2,1 milhões de tokens de entrada no piloto (desenho), de 1 a 2 horas na lab7 para o gerador e outro tanto para o juiz, com a mesma conta.

## Determinismo

- vLLM aceita `temperature: 0` e `seed`, que são o que o `ChatModel` já envia (`llm_writer.py`: temperatura 0, `seed` quando dado, `reasoning_effort` quando dado, campo de tokens configurável com `--llm-token-field`).
- **Mas o vLLM não garante resultados reprodutíveis por padrão**: a página de reprodutibilidade diz que só valem na mesma máquina e mesma versão, e que o modo online só tem a "invariância de lote" como recurso, porque a saída depende de quantas requisições estão juntas no lote. Com o lote variando (muitas simultâneas) e kernels de 4 bits, dois bytes iguais entre execuções não é esperado. Não verifiquei se a invariância de lote funciona com kernels de 4 bits (Marlin) e com cada um desses modelos na 4090 ou na A4000; a página não diz.
- Consequência prática, igual à regra da 0010: o corpus que sustenta um número é o corpus renderizado com o seu cache; o manifesto deve gravar, além do que já grava, a versão do vLLM, o driver/CUDA, a GPU, o nome e o hash de revisão do checkpoint, a quantização, o `max-model-len`, o `max-num-seqs` e os `--default-chat-template-kwargs`. Com 1 requisição por vez, a repetição é muito mais provável, ao custo de 3 a 5 vezes mais tempo (o escritor passaria de cerca de 40 min para algo como 2,5 a 3 h na lab7).
- A reprodução bit a bit em outra máquina (A4000 em vez da 4090) não deve ser esperada.

## Riscos

1. **O checkpoint de 4 bits é de terceiros.** Para o Qwen3.8-27B existe FP8 oficial (e o 2.4T), mas não 4 bits oficial; o mesmo vale para o Gemma 4 31B. Qualidade e fidelidade do checkpoint (calibração, que dados usou, se o codificador de visão foi mantido) não foram verificadas. Fixar a revisão, anotar o hash, e conferir uma amostra contra o BF16 de uma API ou de uma máquina maior antes de adotar. A quantização afeta mais os modelos pequenos (PROPOR 2026, relato lido em resumo), então o 14B Q4 é o mais exposto.
2. **O ajuste de tamanho na lab7 é apertado**, principalmente o Gemma 4 31B (18 a 20 GB de pesos em 24 GB): relatos de VRAM acima do esperado com vLLM em quantizações de 4 bits e um relato de queda para 7 a 8 tok/s com KV na RAM (em outro motor). Medir o que cabe antes: reduzir `--max-model-len` até subir; se não subir com folga, usar o 26B A4B.
3. **vLLM do lab pode estar velho para esses modelos.** Gemma 4 exige 0.25.0 ou mais novo, Qwen3.8 exige 0.17.0 ou mais novo e transformers 5.8.0 ou mais novo, Ministral 3 pede 0.12.0 ou mais novo, e o Qwen3.5-9B pede o nightly no cartão. Outro usuário roda vLLM no lab, mas não sei qual versão; não dá para mudar a versão dele. Se ela for antiga, subir um ambiente separado (container ou venv) com o vLLM que o modelo pede. O CUDA de 12.8 da lab0 pode limitar as rodas do vLLM: não verificado.
4. **A API do projeto manda `reasoning_effort` e não manda `chat_template_kwargs`.** No vLLM o modelo que pensa por padrão (Qwen3.8) se desliga com `chat_template_kwargs {"enable_thinking": false}` ou, para o servidor todo, com `--default-chat-template-kwargs '{"enable_thinking": false}'` (a receita do vLLM mostra as duas). Sem isso o Qwen gasta os 4000 tokens pensando, como o Gemini fez na 0010. Se `reasoning_effort` é aceito e traduzido pelo vLLM nesses modelos é incerto: usar a configuração do servidor, e deixar `--llm-effort` vazio e o nome do modelo com o sufixo `no-think` no relatório. O Ministral Instruct não pensa.
5. **Licença do Gemma 4.** O cartão e o blog do Google dizem Apache 2.0, "comercialmente permissivo". A página antiga de termos do Gemma (que tinha política de uso proibido) remete a "a licença do Gemma 4" para esses modelos; **não li o texto dessa licença**. Ler antes de publicar, para confirmar que não há cláusula sobre uso do resultado ou sobre publicar benchmarks. Qwen3.8 (Apache 2.0, pelo cartão), Ministral 3 (Apache 2.0, pelo cartão) e Qwen3.5-9B (Apache 2.0, pelo cartão) são mais simples, mas o texto da licença de cada um também não foi lido, só o cartão.
6. **Português não tem benchmark próprio em nenhuma fonte que li**: só "mais de 140 línguas" (Gemma), "201 línguas e dialetos" (Qwen) e listas de línguas (Mistral). Não achei teste de português para Qwen3.8 nem Gemma 4. A revisão manual da 0010 (cada página ao lado dos fatos) é a única medida real; fazê-la nos dois idiomas com o escritor escolhido antes de gerar o corpus todo. O Gemma 3 27B foi considerado o melhor aberto para português europeu em um relatório (AMALIA); é para a geração anterior e para português de Portugal.
7. **Chat de fontes secundárias.** Várias coisas daqui vêm de blogs e de fóruns (VRAM, tok/s, qualidade de quantização). As fontes primárias que li são os cartões do Hugging Face, as receitas do vLLM, o blog do Google, o README do Qwen e a página de reprodutibilidade do vLLM.
8. **Mudanças no ranking.** As listas de "melhores abertos" de novembro de 2026 (Kimi K3.1, DeepSeek V4.1, GLM-5.3, Hy4, Muse Spark Open) são modelos muito maiores que não cabem nas máquinas; não são candidatos. Não achei modelos menores novos (por exemplo Qwen3.8 abaixo de 27 B, Gemma 4 acima de 31 B, Ministral 4) que cabessem, mas a busca não é exaustiva.
9. **A lab8 ocupada e o gateway** ficam fora de todo o plano. Se a lab8 liberar, duas réplicas de 4 bits (uma por placa) dobram a vazão sem mudar qualidade.
10. **A saída do D e do escritor muda o resultado do experimento.** Trocar de modelo muda o corpus e o índice do braço D: os números de recuperação já registrados (preregistro 2a) não são comparáveis aos de um novo escritor sem rodar de novo.

## Não verificado

- Qualquer vazão, VRAM e tempo na máquina do lab: tudo é estimativa.
- Que os checkpoints de 4 bits citados existem na revisão certa, carregam no vLLM instalado e mantêm qualidade.
- A versão do vLLM, do driver e das rodas nas máquinas do lab; compatibilidade com CUDA 12.8 (lab0) e 13.2.
- O texto da licença do Gemma 4 e o texto de licença de cada modelo (só li os cartões).
- Qualidade em português de cada modelo e se o Ministral 3 14B segue as instruções estritas do escritor.
- Invariância de lote do vLLM com esses kernels e essas placas.
- Se o Qwen3.8 e o Gemma 4 desligam o pensamento pelo mecanismo descrito com o vLLM instalado, e se `reasoning_effort` é aceito.
- Existência de modelos abertos menores e mais novos que os achados.

## Fontes (consultadas em 2026-11-28)

Lidas diretamente (primárias):
- Cartão Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Coleção Qwen3.8: https://huggingface.co/collections/Qwen/qwen38
- README Qwen3.8: https://raw.githubusercontent.com/QwenLM/Qwen3.8/main/README.md
- Receita vLLM Qwen3.8-27B: https://recipes.vllm.ai/Qwen/Qwen3.8-27B.md
- Cartão Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Cartão Gemma 4 31B-it: https://huggingface.co/google/gemma-4-31B-it
- Anúncio do Gemma 4 (Google, 2026-04-02): https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Receita vLLM Gemma 4 26B-A4B: https://recipes.vllm.ai/Google/gemma-4-26B-A4B-it
- Cartão Ministral 3 14B Instruct: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512
- Cartão Ministral 3 8B Instruct: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
- Reprodutibilidade no vLLM: https://docs.vllm.ai/en/latest/usage/reproducibility.html

Só em resumo de busca (não abri a página):
- Mistral 3 e Ministral 3: https://mistral.ai/news/mistral-3 e https://arxiv.org/abs/2601.08584
- Mistral Small 4 (119 B, grande demais): https://mistral.ai/news/mistral-small-4/
- Modelos suportados no vLLM: https://docs.vllm.ai/en/latest/models/supported_models.html
- Listas de melhores abertos, novembro de 2026: https://www.morphllm.com/best-open-source-llm, https://geotoolbox.ai/blog/best-open-source-llms, https://benchlm.ai/best/open-source
- Tom's Hardware, Qwen 3.8 27B (4 bits cerca de 17 GB; lido só o começo): https://www.tomshardware.com/tech-industry/artificial-intelligence/benchmarking-qwen-3-8-27b-on-rtx-5090-and-beyond-vram-capacity-alone-cant-overcome-severe-software-and-inference-engine-bottlenecks
- Guia de VRAM do Gemma 4 (blog, secundária): https://dev.to/jovan_chan_9500711396d4e6/google-gemma-4-for-local-ai-which-size-fits-your-gpu-2026-guide-4l4b
- vLLM + Gemma 4 na RTX 4090 (blog): https://markaicode.com/benchmarks/vllm-gemma-4-rtx-4090-throughput-benchmark/
- Quantizações de 4 bits do Qwen3.8-27B (terceiros): https://huggingface.co/barrydeen/Qwen3.8-27B-AWQ-4bit e https://friendli.ai/models/barrydeen/Qwen3.8-27B-AWQ-4bit
- Gemma 4 31B 4 bits (terceiros): https://huggingface.co/QuantTrio/gemma-4-31B-it-AWQ-6Bit e https://www.spheron.network/tools/gpu-recommender/cyankiwi/gemma-4-31B-it-AWQ-4bit/
- Termos antigos do Gemma, que remetem à licença do Gemma 4: https://ai.google.dev/gemma/terms
- AMALIA, português europeu: https://arxiv.org/html/2603.03543 ; PROPOR 2026 sobre quantização e tradução: https://aclanthology.org/2026.propor-1.94/
- gpt-oss-20b (Apache 2.0, 16 GB, agosto de 2025; sem sucessor encontrado; não adotado por falta de dado em português): https://openai.com/index/introducing-gpt-oss/

## Ids verificados em 2026-11-28

Consultado só na web (API pública do Hugging Face, configs e documentação do vLLM); nenhum peso foi baixado. Tamanhos em GB decimais (soma dos arquivos safetensors). A VRAM é estimativa minha (pesos + cache KV a partir do config + cerca de 1 a 2 GB de ativações e grafos CUDA), não medida.

### (a) Ministral 3 14B Instruct, 4 bits, RTX A4000 (16 GB)

- Oficial: [mistralai/Ministral-3-14B-Instruct-2512](https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512), revisão `d5c22c88d8d86ab6a1eb7a0a804720a111810dee`. Está em FP8, não em 4 bits: cerca de 15,7 GB de pesos (o repositório todo tem 31,5 GB porque repete os pesos em `consolidated.safetensors`). Não cabe com folga em 16 GB.
- Checkpoint de 4 bits adotado: [cyankiwi/Ministral-3-14B-Instruct-2512-AWQ-4bit](https://huggingface.co/cyankiwi/Ministral-3-14B-Instruct-2512-AWQ-4bit) (AWQ, compressed-tensors; autor cyankiwi; 1292 downloads, terceiros), revisão `99f3df6a39e89502e8323413d032822ff31e9dc4`. Pesos: 10,4 GB (3 shards; o `consolidated.safetensors` de 10,4 GB repete o conteúdo, então baixar só os `model-*`).
- Alternativa mais baixada: [unsloth/Ministral-3-14B-Instruct-2512-bnb-4bit](https://huggingface.co/unsloth/Ministral-3-14B-Instruct-2512-bnb-4bit) (bitsandbytes), revisão `16b0a2b68607ad9e0b4d6db75f5bd2384040683c`, 9,8 GB, 3329 downloads. bitsandbytes roda no vLLM, mas é mais lento.
- Licença: Apache 2.0 (oficial e quantizações). Contexto máximo: 262144 tokens (config).
- Quantização: AWQ 4 bits em formato compressed-tensors, suportado pelo vLLM (a etiqueta `vllm` consta no cartão; não testei).
- KV (40 camadas, 8 cabeças KV, dim 128, 16 bits): cerca de 0,16 MB por token. VRAM estimada: 8k de contexto, cerca de 13 GB; 16k, cerca de 14 GB. Cabe na A4000 (cerca de 15,7 GB úteis), com margem curta; usar `--gpu-memory-utilization` 0,90 e `--max-model-len`.

### (b) Qwen3.8-27B, 4 bits, RTX 4090 (24 GB)

- Oficial: [Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B), revisão `37561816e66b5b9153b1b64c10968c18c1e6f4a0`. BF16, 27,8 bilhões de parâmetros (cerca de 55 GB em 18 shards); sem 4 bits oficial. O cartão se chama Qwen3.8-27B, sem sufixo "Instruct" (não encontrei um repositório Instruct separado).
- Checkpoint de 4 bits adotado: [cyankiwi/Qwen3.8-27B-AWQ-INT4](https://huggingface.co/cyankiwi/Qwen3.8-27B-AWQ-INT4) (AWQ INT4, compressed-tensors; autor cyankiwi; 890668 downloads, o AWQ mais baixado), revisão `e3a700906e6a73ba4290b1873dc2ba8198527ab5`. Pesos: 21,0 GB (5 shards).
- Não adotado: [barrydeen/Qwen3.8-27B-AWQ-4bit](https://huggingface.co/barrydeen/Qwen3.8-27B-AWQ-4bit), revisão `e6b4b8b025f85b3e18f13281db576e0b7d5fe314`, 27,7 GB de pesos (não cabe em 24 GB).
- Licença: Apache 2.0. Contexto máximo: 262144 tokens (config).
- Quantização: AWQ INT4 em compressed-tensors, suportado pelo vLLM. Arquitetura `qwen3_5` (atenção híbrida: 16 camadas de atenção plena e 48 lineares), coberta na [receita do vLLM](https://recipes.vllm.ai/Qwen/Qwen3.8-27B.md).
- KV (16 camadas plenas, 4 cabeças KV, dim 256): cerca de 0,07 MB por token, mais estado das camadas lineares. VRAM estimada: 8k, cerca de 22,5 a 23 GB; 16k, cerca de 23 a 23,5 GB. Cabe na 4090 (24 GB) com margem muito curta; com 16k usar `--gpu-memory-utilization` 0,95 e `--max-num-seqs` baixo.

### vLLM

- Versão atual: 0.34.0, publicada em 2026-11-16 ([releases](https://github.com/vllm-project/vllm/releases), [PyPI](https://pypi.org/project/vllm/)).
- CUDA: os binários de release são compilados com CUDA 13.0 por padrão (`pip install vllm` já traz cu130; o 0.32.0 foi o último com CUDA 12.9); exigem driver compatível com CUDA 13, e o driver com CUDA 13.2 serve ([instalação](https://docs.vllm.ai/en/latest/getting_started/installation/gpu/)). Só o nightly usa cu132 por padrão.
- Python: a página de instalação indica Python 3.11 a 3.14 no Linux; as wheels são `cp38-abi3`, logo servem ao 3.12. Wheels Linux x86_64 (manylinux_2_28) de cerca de 239 MB; Windows não tem wheel (usar Linux ou WSL).
- Tamanho da instalação: a wheel de 239 MB não inclui o PyTorch; com torch CUDA 13 e dependências a instalação costuma passar de 8 GB (estimativa minha, não confirmada).
