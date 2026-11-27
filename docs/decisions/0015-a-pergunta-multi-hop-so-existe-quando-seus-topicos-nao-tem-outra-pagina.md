# 0015. Uma pergunta multi-hop do corpus template só existe quando os dois tópicos que ela cita não aparecem em outra página

Data: 2026-11-21. Muda as perguntas multi-hop de todo corpus novo; os documentos, os esqueletos, os rótulos do oracle e as perguntas factuais não mudam, e o primeiro corpus continua regenerável.

## Contexto

O gerador de perguntas faz uma pergunta multi-hop para cada par de seções vizinhas de tópicos diferentes ("Relacione A e B no documento") e espera as duas páginas de que o par saiu. A pergunta cita os dois tópicos e nada mais. Quando o documento traz um deles em outra página, essa página responde tão bem quanto a esperada, e um recuperador que a devolve é pontuado como erro. A decisão 0005 fez o item multi-hop esperar todas as páginas, e uma correção anterior do gerador de esqueletos sorteou cada fato uma vez por documento, o que resolveu as perguntas factuais; o par de tópicos ficou de fora.

No corpus de 40 documentos medido na fase 1, `python scripts/multi_hop_labels.py runs/c1` conta 33 das 58 perguntas multi-hop com uma página concorrente, e 11 pares de tópicos perguntados duas vezes no mesmo documento, lidos nas duas ordens, cada leitura com páginas diferentes. As 227 perguntas factuais não têm o problema. O efeito nas medidas é sobre as linhas multi-hop (`set_rr`, `coverage`) e sobre `contained_rr` e `page_rr`, que as incluem; a verificação feita com os relatórios gravados mostrou que a ordem entre C e D muda conforme as perguntas multi-hop entram ou saem.

## Decisão

1. **A regra padrão do comando `corpus` passa a ser `unique-topics`.** Uma pergunta multi-hop só é feita para duas seções vizinhas de tópicos diferentes quando nenhum dos dois tópicos aparece em outra página do documento, de modo que o par de páginas esperado é a única resposta certa. Os documentos sem essa configuração ficam sem pergunta multi-hop, e os documentos rasos, de um tópico só, nunca tiveram uma.

2. **A regra antiga fica disponível como `--multi-hop-rule adjacent`.** Ela regenera o primeiro corpus byte a byte (as perguntas saem idênticas às de `runs/c1`, conferidas com `cmp` quando a regra entrou), e os goldens de paridade com o produto continuam presos a ela. O manifesto de um corpus grava `multi_hop_rule`; um manifesto sem o campo é do primeiro corpus.

3. **Nenhuma medida anterior se refaz por obrigação.** Só as perguntas multi-hop mudam com a regra, então o satélite, os checkpoints e o cache dos provedores servem aos dois corpora. O que o texto cita de uma rodada diz em qual das duas regras ela rodou, e `scripts/multi_hop_labels.py` é o que se roda antes de ler as linhas multi-hop de um corpus novo.

4. **O custo é poder.** Com a regra nova o mesmo corpus de 40 documentos tem 25 perguntas multi-hop, não 58, e o `set_rr` deles separa poucos pares. Um corpus maior ou um segundo corpus com outra semente é o caminho para recuperar o poder, e não uma regra mais frouxa; a semente 20261121, com 28 perguntas multi-hop, repõe parte dele (53 juntas com o corpus corrigido).

## Consequências

E1, o efeito em B sob cada sinal e o seletor do satélite rodaram no corpus de mesmos documentos com a regra nova (relatórios em `experiment/results/2026-11-21-corpus-regra-multi-hop/`, no PR do relatório). As onze diferenças de `contained_rr` em que o texto se apoia mantêm o sinal e a detectabilidade: B acima de F sob o oracle e sob os três segmentadores, B abaixo de C sob o oracle e S1 e empatado sob S0 e S2, o seletor sem separar B de F. A diferença de B para F em `page_rr` sob o oracle deixa de ser detectável, e a ordem entre C e D inverte, sem comparação pareada para ela. A segmentação não lê pergunta nenhuma e não foi refeita.

O que esta decisão não resolve. Uma pergunta cujo texto cita a página certa quase literalmente continua a sonda mais fraca possível, como diz a docstring de `derive_questions`; o corpus escrito por modelo, com o filtro de consistência da decisão 0010, é o que faz perguntas como um estudante faria, e a regra de pares vale para ele também (`consistency_filter` a recebe).
