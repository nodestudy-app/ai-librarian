## Esperança

Esta seção apresenta os pontos sobre esperança, independência e covariância. Os pontos principais são os seguintes:

- A esperança de uma variável aleatória discreta é a soma dos valores ponderados por suas probabilidades.
- Variáveis independentes têm covariância zero.
- Covariância zero não implica independência.

Dessa forma, a esperança de uma variável aleatória discreta é obtida pela soma de seus valores ponderados pelas respectivas probabilidades, enquanto a relação entre independência e covariância vale apenas em um sentido: variáveis independentes têm covariância zero, mas covariância zero não implica independência.

## Leis dos gases

A lei dos gases ideais relaciona pressão, volume, quantidade de matéria e temperatura por $PV = nRT$. A pressão parcial de um gás numa mistura é a pressão que ele exerceria sozinho no mesmo volume e temperatura.

| Conceito | Elementos envolvidos | Descrição |
| --- | --- | --- |
| Lei dos gases ideais | Pressão, volume, quantidade de matéria e temperatura | Relaciona essas grandezas por $PV = nRT$ |
| Pressão parcial | Um gás numa mistura, mesmo volume e mesma temperatura | Pressão que o gás exerceria sozinho nessas condições |

Assim, $PV = nRT$ expressa a relação entre pressão, volume, quantidade de matéria e temperatura na lei dos gases ideais, enquanto a pressão parcial de um gás numa mistura corresponde à pressão que ele exerceria sozinho no mesmo volume e temperatura.

## Supremo

Para compreender o conceito de supremo de um conjunto $A$, partimos da noção de cota superior desse conjunto. Dizemos que um número $M$ é uma cota superior de um conjunto $A$ quando $M$ é maior ou igual a todo elemento de $A$. Em termos simbólicos, essa condição significa que, qualquer que seja o elemento $x$ pertencente a $A$, vale a desigualdade abaixo.

$$
x \le M \quad \text{para todo } x \in A
$$

Assim, toda cota superior de $A$ funciona como um limite que nenhum elemento de $A$ ultrapassa. Entre todas as cotas superiores de $A$, interessa-nos identificar aquela que é a menor possível. O supremo de $A$ é justamente a menor das cotas superiores de $A$. Se chamarmos de $s$ o supremo de $A$, então $s$ deve cumprir duas exigências que decorrem diretamente dessas definições. Em primeiro lugar, por ser uma cota superior de $A$, o número $s$ é maior ou igual a todo elemento de $A$. Em segundo lugar, por ser a menor das cotas superiores de $A$, o número $s$ é menor ou igual a qualquer outra cota superior $M$ de $A$.

$$
s \le M
$$

Portanto, o supremo de $A$ reúne essas duas características: ele é maior ou igual a todo elemento de $A$ e, ao mesmo tempo, é a menor entre todas as cotas superiores de $A$.

## Sequências de Cauchy

Uma sequência $(x_n)$ é de Cauchy quando, para todo $\varepsilon$ positivo, existe um índice a partir do qual dois termos quaisquer da sequência distam menos que $\varepsilon$. Em termos simbólicos, essa condição significa que, dado $\varepsilon > 0$, pode-se encontrar um índice $N$ tal que, para quaisquer índices $m$ e $n$ maiores ou iguais a $N$, a distância entre $x_m$ e $x_n$ é estritamente menor que $\varepsilon$:

$$
\forall \varepsilon > 0, \ \exists N \ \text{tal que} \ m, n \ge N \implies |x_m - x_n| < \varepsilon.
$$

Essa propriedade exige apenas que os termos da sequência se aproximem uns dos outros à medida que os índices avançam, sem mencionar um limite específico. Nos números racionais, no entanto, essa aproximação mútua não garante a convergência dentro do próprio conjunto $\mathbb{Q}$. Existem em $\mathbb{Q}$ sequências de Cauchy que não convergem em $\mathbb{Q}$, como ocorre com as aproximações decimais de $\sqrt{2}$. Já no conjunto dos números reais, a situação é diferente, pois em $\mathbb{R}$ toda sequência de Cauchy converge. Esse fato equivale exatamente à completude de $\mathbb{R}$.
