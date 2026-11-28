## Espaços vetoriais

Os espaços vetoriais formam a estrutura central da álgebra linear, e compreender seus subespaços e questões de dependência linear é essencial para o estudo do assunto. Um ponto fundamental diz respeito à dependência linear em dimensões superiores. Em $\mathbb{R}^3$, quatro vetores quaisquer são sempre linearmente dependentes. Isso significa que, ao tomarmos quatro vetores nesse espaço, um deles sempre poderá ser escrito como combinação linear dos demais, pois o número de vetores excede o que o espaço comporta de forma independente. Outro conceito importante é o posto de uma matriz. O posto de uma matriz é o número máximo de colunas linearmente independentes. Dessa forma, o posto mede até onde a independência linear vai dentro da matriz, e ele pode ser determinado examinando-se as colunas e identificando quantas delas são linearmente independentes entre si. Além disso, ao estudarmos subconjuntos de um espaço vetorial, precisamos de critérios para reconhecer estruturas menores que ainda preservam a estrutura do espaço. Um subespaço vetorial precisa conter o vetor nulo e ser fechado para soma e para multiplicação por escalar. Em outras palavras:

- se $u$ e $v$ pertencem ao subespaço, então $u + v$ também deve pertencer a ele;
- se $u$ pertence ao subespaço e $\alpha$ é um escalar, então $\alpha u$ também deve pertencer a ele;
- o vetor nulo deve pertencer ao subespaço, garantindo que o conjunto não seja vazio e que tenha um elemento neutro.

Esses três aspectos se conectam: a dependência linear limita quantos vetores independentes podemos ter, o posto quantifica essa independência nas matrizes, e os subespaços descrevem os ambientes em que essas relações lineares ocorrem.

## Trabalho e energia

O trabalho realizado pelas forças que atuam sobre um corpo está diretamente associado às transformações de energia que ocorrem durante o movimento. Quando uma força realiza trabalho sobre um sistema, a energia desse sistema pode se modificar, seja na forma de energia cinética, seja na forma de energia potencial. A soma dessas duas formas constitui a energia mecânica total do sistema, que pode ser escrita como $E = K + U$. Em muitas situações práticas, porém, parte da energia mecânica se transforma em outras formas de energia, como o calor gerado pelo atrito. As forças responsáveis por essa transformação são chamadas de forças dissipativas. Quando elas estão presentes, a energia mecânica total do sistema diminui ao longo do tempo. Na ausência de forças dissipativas, a energia mecânica total se conserva. Isso significa que, em um sistema no qual atuam apenas forças não dissipativas, o valor de $E = K + U$ permanece constante, de modo que eventuais variações na energia cinética são compensadas por variações opostas na energia potencial.

## Derivada

A derivada de uma função em um ponto é um conceito central do Cálculo, e sua interpretação mais importante é geométrica. Quando calculamos a derivada em um ponto, obtemos um número que descreve o comportamento do gráfico da função exatamente naquele lugar. A tabela a seguir resume essa interpretação.

| Aspecto | Descrição |
| --- | --- |
| Objeto | A derivada da função em um ponto |
| Interpretação geométrica | A inclinação da reta tangente ao gráfico nesse ponto |

Em outras palavras, se conhecemos o valor da derivada em um ponto, conhecemos a inclinação da reta tangente ao gráfico nesse ponto. Isso significa que a derivada traduz, em um único número, como a reta tangente se inclina em relação ao eixo horizontal no ponto considerado. Assim, a derivada conecta o cálculo algébrico à geometria do gráfico: cada valor obtido corresponde diretamente à inclinação da tangente no ponto em questão.

## Genética mendeliana

Mendel formulou suas leis a partir de cruzamentos controlados com ervilhas, e a primeira delas estabelece que cada característica é determinada por um par de fatores que se separam na formação dos gametas. Assim, um indivíduo com fatores $Aa$ produz gametas $A$ e $a$ em igual proporção, enquanto um homozigoto $AA$ produz apenas gametas $A$. Essa separação permite analisar o cruzamento-teste, no qual um indivíduo de fenótipo dominante é cruzado com um homozigoto recessivo $aa$. Se o indivíduo dominante for homozigoto $AA$, todos os descendentes serão $Aa$, exibindo o fenótipo dominante. Se ele for heterozigoto $Aa$, metade dos descendentes será $Aa$ e metade será $aa$, revelando o fenótipo recessivo. Portanto, o cruzamento-teste com um homozigoto recessivo revela se um indivíduo dominante é homozigoto ou heterozigoto. A segunda lei, por sua vez, considera dois pares de genes que se transmitem de forma independente. Ao cruzar dois duplo-heterozigotos $AaBb$, cada um produz quatro tipos de gametas com frequências iguais: $AB$, $Ab$, $aB$ e $ab$. O quadro de cruzamento resulta em dezesseis combinações igualmente prováveis, e agrupando os fenótipos obtemos a proporção

$$9 : 3 : 3 : 1,$$

em que $9$ corresponde aos indivíduos com ambos os fenótipos dominantes, $3$ a cada classe com um fenótipo dominante e o outro recessivo, e $1$ aos indivíduos com ambos os fenótipos recessivos. Observe que a primeira lei fundamenta o raciocínio: é porque os fatores se separam na formação dos gametas que podemos prever as proporções do cruzamento-teste e, combinando dois pares independentes, obter a proporção $9:3:3:1$ dos duplo-heterozigotos.
