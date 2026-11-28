## Intervalo de confiança

Quando a variância da população é desconhecida, não é possível usar diretamente a distribuição normal para construir o intervalo de confiança para a média. Nesse caso, substituímos o desvio padrão populacional $\sigma$ pelo desvio padrão amostral $s$, obtendo a estatística

$$t = \frac{\bar{X} - \mu}{s/\sqrt{n}}$$

Se a amostra é retirada de uma população normal, essa estatística segue a distribuição t de Student com $n - 1$ graus de liberdade. O intervalo de confiança para a média é então construído a partir dessa distribuição, na forma

$$\bar{x} \pm t_{\alpha/2,\, n-1} \frac{s}{\sqrt{n}}$$

em que $t_{\alpha/2,\, n-1}$ é o valor crítico da distribuição t de Student com $n - 1$ graus de liberdade. Assim, com variância desconhecida e amostra de população normal, o procedimento correto é sempre utilizar a distribuição t de Student com $n - 1$ graus de liberdade.

## Intervalo de confiança

Um intervalo de confiança é um procedimento estatístico que produz, a partir dos dados de uma amostra, um intervalo de valores plausíveis para um parâmetro desconhecido. A interpretação correta do nível de confiança exige cuidado, pois ele não se refere a uma probabilidade de acerto para o intervalo calculado em um único estudo. Um intervalo de 95% de confiança é produzido por um procedimento que cobre o parâmetro verdadeiro em 95% das amostras repetidas. Ou seja, se o procedimento de construção do intervalo fosse aplicado muitas vezes, em amostras repetidas da mesma população, espera-se que aproximadamente 95% dos intervalos assim obtidos contenham o valor verdadeiro do parâmetro. Dessa forma, a confiança de 95% é uma propriedade do método de construção do intervalo, e não do intervalo particular calculado com os dados observados. O parâmetro é fixo, e a variabilidade está nos intervalos obtidos de amostra em amostra.

## Intervalo de confiança

O intervalo de confiança é uma ferramenta que permite relacionar diretamente a estimação de parâmetros com a realização de testes de hipóteses. Essa conexão é especialmente útil quando comparamos duas populações por meio de suas médias.

- Um intervalo de 95% para a diferença entre duas médias que não contém zero corresponde a rejeitar a igualdade das médias ao nível de 5%.
- A margem de erro de um intervalo de confiança é metade de sua largura.

A primeira propriedade mostra que a leitura de um intervalo de confiança vai além da simples estimação: se o valor zero não pertence ao intervalo para a diferença entre as médias, concluímos, ao nível de 5%, que as médias são distintas. Em outras palavras, o intervalo de 95% para a diferença $ \mu_1 - \mu_2 $ funciona como um teste bilateral da hipótese de igualdade das médias, com nível de significância de 5%. Já a segunda propriedade descreve a estrutura interna do intervalo: a margem de erro, que é a quantidade somada e subtraída em torno da estimativa pontual, corresponde exatamente à metade da largura total do intervalo. Assim, conhecendo a largura, obtemos imediatamente a margem de erro, e vice-versa.

## Intervalo de confiança

O intervalo de confiança quantifica a incerteza da estimativa de um parâmetro por meio de uma faixa de valores plausíveis. Quando a variância da população é conhecida, o intervalo de 95% para a média é construído a partir da média amostral, tomando a média amostral mais ou menos 1,96·σ/√n. Em notação formal, escrevemos

$$\bar{x} \pm 1{,}96\,\frac{\sigma}{\sqrt{n}}.$$

A largura desse intervalo é, portanto, o dobro da margem de erro, isto é,

$$L = 2 \times 1{,}96\,\frac{\sigma}{\sqrt{n}} = \frac{3{,}92\,\sigma}{\sqrt{n}}.$$

Observe que a largura é proporcional ao inverso da raiz quadrada do tamanho da amostra. Essa relação tem uma consequência prática importante: para reduzir pela metade a largura do intervalo é preciso quadruplicar o tamanho da amostra. De fato, se desejamos que a nova largura seja $L/2$, devemos ter $1/\sqrt{n'} = (1/2)\,(1/\sqrt{n})$, o que implica $n' = 4n$. Em outras palavras, ganhos de precisão tornam-se cada vez mais caros em termos de observações adicionais, pois cada redução pela metade da largura exige quadruplicar $n$. Há ainda outra forma de modificar o intervalo, que não envolve coletar mais dados. Aumentar o nível de confiança, mantido o tamanho da amostra, alarga o intervalo. Isso ocorre porque um nível de confiança maior corresponde a um quantil maior que 1,96, multiplicando a margem de erro por um fator mais amplo. Assim, existe um equilíbrio inerente ao procedimento: com o mesmo tamanho de amostra, ganhar confiança significa abrir mão de precisão, enquanto ganhar precisão sem perder confiança exige aumentar o tamanho da amostra, conforme a relação de proporcionalidade vista acima.
