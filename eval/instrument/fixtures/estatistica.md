# Estatística: estimação e testes

Este documento existe para COMPETIR com probabilidade.md no vocabulário. Os dois falam de média,
variância, distribuição e esperança, mas respondem a perguntas diferentes: probabilidade.md descreve
o modelo (a variável aleatória e seus parâmetros), enquanto este descreve o que se faz com uma
amostra. Um item do eval que confunda os dois está medindo recuperação lexical, não semântica.

## Média amostral e variância amostral

Dada uma amostra $x_1, \ldots, x_n$, a média amostral é $\bar{x} = \frac{1}{n}\sum_i x_i$ e a
variância amostral é

$$s^2 = \frac{1}{n-1}\sum_i (x_i - \bar{x})^2.$$

O divisor $n-1$, e não $n$, é o que torna $s^2$ um estimador não viesado da variância populacional:
usar $n$ subestima sistematicamente a dispersão, porque os desvios são medidos em relação à própria
média da amostra. Esse é o ponto que separa a variância amostral da variância de uma distribuição.

## Intervalo de confiança para a média

Um intervalo de confiança de 95% para a média populacional tem a forma
$\bar{x} \pm t_{n-1} \cdot s/\sqrt{n}$, com $t$ da distribuição t de Student com $n-1$ graus de
liberdade. O intervalo não diz que há 95% de probabilidade de a média estar nele: a média
populacional é fixa. A afirmação correta é sobre o procedimento, que cobre a média em 95% das
amostras possíveis.

## Erro padrão

O erro padrão da média é $s/\sqrt{n}$. Ele mede a variabilidade da MÉDIA AMOSTRAL de amostra para
amostra, e não a dispersão dos dados, que é $s$. Quadruplicar o tamanho da amostra reduz o erro
padrão pela metade, o que explica o retorno decrescente de coletar mais dados.
