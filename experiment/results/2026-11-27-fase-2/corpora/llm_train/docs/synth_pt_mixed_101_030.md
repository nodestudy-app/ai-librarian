## Estequiometria

A estequiometria permite prever as quantidades de reagentes e produtos em uma reação química. Para isso, é fundamental considerar que os reagentes nem sempre estão presentes nas proporções exatas indicadas pela equação química balanceada. Quando isso acontece, um dos reagentes se torna o fator determinante do processo. O reagente limitante é o que se esgota primeiro e determina a quantidade máxima de produto. Os pontos essenciais sobre o reagente limitante são:

- ele é o reagente que se esgota primeiro durante a reação;
- ele determina a quantidade máxima de produto que pode ser formada.

Assim, enquanto o reagente limitante for consumido, a reação prossegue; quando ele termina, a reação não pode mais ocorrer, mesmo que ainda exista quantidade dos demais reagentes. Por essa razão, o cálculo estequiométrico da quantidade máxima de produto deve sempre ser feito com base no reagente limitante, e não nos reagentes que estão em excesso. Em resumo, identificar qual reagente se esgota primeiro é o passo essencial para saber até onde a reação pode chegar e quanto de produto é possível obter.

## Algoritmos de ordenação

Um algoritmo de ordenação é estável quando preserva a ordem relativa de elementos com chaves iguais. Essa propriedade significa que, se dois elementos possuem a mesma chave, a ordem em que eles aparecem na sequência original é mantida após a ordenação. A estabilidade é relevante porque, em muitas aplicações, os registros carregam informações adicionais além da chave utilizada para a ordenação, e preservar a ordem relativa original pode ser desejável. Além disso, a estabilidade permite que ordenações sucessivas por chaves diferentes produzam resultados consistentes, pois a ordem estabelecida por uma ordenação anterior não é destruída pela ordenação seguinte quando as chaves coincidem. Assim, ao analisar um algoritmo de ordenação, é importante verificar se ele é estável, ou seja, se ele preserva a ordem relativa de elementos com chaves iguais.

## Números complexos

Nesta seção, organizamos dois resultados fundamentais sobre números complexos, mostrando como a forma polar facilita o entendimento de um deles e como o outro descreve o comportamento das raízes de polinômios.

| Resultado | Enunciado | Consequência prática |
|---|---|---|
| Multiplicação na forma polar | Multiplicar números complexos na forma polar multiplica os módulos e soma os argumentos. | O módulo do produto é o produto dos módulos, e o argumento do produto é a soma dos argumentos. |
| Raízes conjugadas | As raízes complexas não reais de um polinômio de coeficientes reais aparecem em pares conjugados. | Se $z$ é raiz não real, então $\bar{z}$ também é raiz do mesmo polinômio. |

O primeiro resultado mostra que, na forma polar, a operação de multiplicação se traduz em duas operações mais simples sobre módulos e argumentos: os módulos se multiplicam e os argumentos se somam. O segundo resultado descreve uma simetria importante: quando um polinômio tem coeficientes reais, cada raiz complexa não real traz consigo seu conjugado como raiz do mesmo polinômio. Em conjunto, esses dois fatos ilustram como a estrutura dos números complexos organiza tanto as operações aritméticas, por meio da forma polar, quanto a localização das raízes de polinômios com coeficientes reais.

## Algoritmos de ordenação

O counting sort é um algoritmo que ordena inteiros pertencentes a um intervalo pequeno em tempo linear, sem comparar elementos entre si. A ideia central é contar quantas vezes cada valor aparece na entrada. Se $C[i]$ denota o número de ocorrências do valor $i$, então a posição final de um elemento pode ser calculada acumulando essas contagens:

$$C[i] = C[i] + C[i-1]$$

Com esse vetor acumulado, cada elemento é colocado diretamente em sua posição correta no vetor de saída, e a contagem correspondente é decrementada. Como o algoritmo nunca compara um elemento com outro, ele escapa do limite inferior que rege os algoritmos baseados em comparação. O custo total é proporcional ao tamanho da entrada somado ao tamanho do intervalo dos valores, o que resulta em tempo linear quando o intervalo é pequeno.
