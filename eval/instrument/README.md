# O instrumento de 26 itens

Espelho do harness de avaliação do sistema de produção de referência (os documentos e as perguntas de recuperação dele, copiados em 2026-09-16). Quatro documentos **originais** em pt-BR escritos para a avaliação (análise real, estatística, probabilidade, química geral) e 26 perguntas dos autores; nenhum dado de estudante, nenhum texto de produção. Um heading = uma página, a regra do ingestor do produto (`# Título` é a página 1).

`estatistica.md` e `probabilidade.md` dividem vocabulário de propósito (média, variância, distribuição, esperança); dez itens são `HARD/paraphrase-gap`, escritos como um aluno pergunta e evitando as palavras da passagem-alvo.

## Linha de base registrada (text-embedding-3-small, `page_tolerance=0`, n=26)

2026-07-31, pós-processamento desligado:

| top_k | file_hit | mrr | page_hit | page_mrr |
|---|---|---|---|---|
| 1 | 0,962 | 0,962 | 0,808 | 0,808 |
| 3 | 1,000 | 0,981 | 0,962 | 0,859 |
| 5 | 1,000 | 0,962 | 1,000 | 0,867 |

2026-09-16, braços de contextual retrieval (hybrid on, cross-lingual off), `page_mrr` em k=5 / k=1:

| braço | k=5 | k=1 |
|---|---|---|
| base (todas as flags off) | 0,853 | 0,846 |
| contexto por chunk (braço D) | 0,873 | 0,769 |
| header do documento | 0,811 | 0,846 |
| header + contexto por chunk | 0,814 | 0,808 |
| rerank (backend=llm) | 0,962 | 0,923 |
| header + rerank | 0,962 | 0,962 |
| contexto por chunk + rerank | 0,962 | 0,923 |

Leitura: `file_hit` saturou; `page_mrr` é o número que se move. Com n=26 sobre 16 chunks, a tabela diz que nenhum prefixo ganhou um default e que o rerank é a alavanca, e não diz mais que isso. Todo braço é um antes/depois sobre os mesmos 26 itens; o corpus sintético é onde n cresce.
