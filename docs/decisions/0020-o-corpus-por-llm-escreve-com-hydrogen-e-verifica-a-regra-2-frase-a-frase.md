# 0020. O corpus por LLM escreve com o Hydrogen, verifica a regra 2 frase a frase e usa um banco de fatos maior

Data: 2026-11-28. Muda o escritor, o filtro e a checagem do corpus por LLM da fase 2b (decisão 0010) e o banco de fatos usado por ele. O corpus template e os corpora c1, c2 e c3 não mudam e regeneram byte a byte.

## Contexto

A decisão 0010 proíbe o escritor de declarar proposições além dos fatos dados para a página (regra 2), e a fase 2b.1 precisa de páginas maiores que o chunk de 2.000 caracteres de C, para que o chunk fixo corte ideias. Em 2026-11-28 quatro execuções de 10 documentos (5 por língua) mostraram que as duas exigências puxam em sentidos opostos:

| execução | escritor / verificador | regra 2 | páginas > 2000 caracteres |
|---|---|---|---|
| teste 2 (`experiment/results/2026-11-28-llm-opcao1-teste2/`) | Ministral 3 14B / Qwen3.8-27B, sem checagem | 32 de 40 páginas violam, 7 com erro factual (`REVISAO_assistida.md`) | 40 de 40 |
| agy v1 (`experiment/results/2026-11-28-llm-agy-teste/`) | Hydrogen / GPT-6 Luna, checagem por página | cumprida, mas 5 documentos excluídos por falso positivo | 0 de 20 |
| agy v2 (`experiment/results/2026-11-28-llm-agy-teste-v2/`) | Hydrogen / GPT-6 Luna, checagem por frase, banco v2 | 9 de 10 páginas auditadas aprovadas | 21 de 32 |

Um escritor que chega a 500 palavras com 1 a 3 fatos inventa matéria; um que obedece escreve cerca de 130 palavras.

## Decisão

1. **Escritor e verificador.** O escritor padrão é `gemini-4-hydrogen-low`, pelo CLI `agy`; o verificador da regra 2 e o filtro de consistência são `gpt-6-luna`, pelo CLI `codex` (famílias diferentes, como a 0010 exige). Os dois rodam na assinatura do autor, sem controle de temperatura nem semente; o cache SQLite garante a repetição exata do que rodou, e o manifesto grava provedor, modelo, versão do CLI e data. O conjunto aberto (Ministral 3 14B e Qwen3.8-27B por vLLM, `configs/llm_models/opcao1.toml`) fica como reavaliação reprodutível.
2. **Especificação comum de conteúdo.** Um único lugar do código (`ALLOWED` e `FORBIDDEN` em `ai_librarian/experiment/llm_writer.py`) gera os prompts de escrita, de checagem e de reparo. Permitido: reformulação de um fato, sua notação formal, passo de derivação que decorre só dos fatos, ligação e enquadramento, inclusive o avaliativo ("X é fundamental"). Proibido: fato novo, definição de termo não dado, exemplo com números, outra lei ou teorema, aplicação.
3. **Verificação por frase com cobertura.** Cada frase é rotulada `fact:<k>`, `link` ou `new`; a página passa sem `new` e com todo fato coberto. Uma frase `new` é reparada sozinha (até 2 vezes), uma página sem cobertura é refeita uma vez, e o documento só sai se a página não se recuperar.
4. **Banco de fatos v2** (`configs/fact_banks/banco-v2.json`, `bank_sha256` 99f08e94…): 78 fatos em 6 tópicos, com 3 a 4 fatos por página e 120 palavras por fato. Os fatos novos foram redigidos por modelo a partir de livros-texto e **não foram revisados pelo autor**; os 18 marcados como discutíveis ficaram de fora, e 7 pares em conflito não caem no mesmo documento.
5. **O resultado do teste v2 é aceito como está**, por decisão do autor, embora dois dos cinco critérios fixados antes do teste não tenham passado:

| critério | resultado | limite |
|---|---|---|
| documentos mantidos | 80% | ≥ 80% |
| páginas aprovadas na auditoria (10 páginas) | 90% | ≥ 95% (não passou) |
| páginas acima de 2000 caracteres | 21 de 32 | todas (não passou) |
| fatos presentes nas páginas mantidas | 32 de 32 | todos |
| perguntas aceitas, com multi-hop | 93% pt, 98% en | ≥ 60% |

## Limitações registradas

- O verificador foi calibrado contra um gabarito marcado por outro modelo (Claude Opus), não pelo autor (`experiment/results/calibracao-regra2/`): revocação de `new` 0,92, mas 16% de falsos positivos nas ligações, contra um limite de 10%. A calibração mede concordância entre modelos.
- A auditoria das 10 páginas também foi feita por modelo.
- O banco v2 não foi revisado pelo autor (item 4); `gas_laws` tem 11 fatos e não sustenta um documento raso de 4 páginas com 3 a 4 fatos por página.
- Rótulos do verificador mudam entre checagens da mesma página, e uma exclusão (pt-004 s02) foi injusta.

## Trabalho futuro (registrado a pedido do autor, não feito)

1. **Fixar 4 fatos por página** com 120 palavras por fato, em vez de aumentar as palavras: das 11 páginas curtas do teste v2, 9 têm 3 fatos, e cerca de 185 palavras por fato seriam necessárias para todas passarem do chunk, o que pressiona o escritor a encher texto.
2. **Abrandar a exclusão:** quando o último reparo falhar, remover só a frase restante, se a cobertura dos fatos continuar completa, em vez de excluir o documento.
3. **Notação formal estrita:** uma equação só conta como notação do fato se cada símbolo dela estiver no fato (o caso de van der Waals, com os termos an²/V² e nb, que o verificador aceitou).
4. **Revisão do banco v2 e do gabarito pelo autor**, antes do corpus confirmatório da 2b.
5. **Modelos com raciocínio** no conjunto aberto, depois que o servidor separar o bloco `</think>` da resposta.
