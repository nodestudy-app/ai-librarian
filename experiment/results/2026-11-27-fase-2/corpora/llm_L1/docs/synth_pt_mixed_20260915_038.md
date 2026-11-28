## Concorrência perfeita

Na concorrência perfeita, o equilíbrio de longo prazo apresenta uma característica fundamental que merece destaque: o preço é igual ao mínimo do custo médio. Isso significa que, quando o mercado atinge esse equilíbrio, as empresas operam sem obter lucro econômico extraordinário. A tabela a seguir organiza essa relação central do modelo.

| Conceito | Condição no equilíbrio de longo prazo |
|---|---|
| Preço | Igual ao mínimo do custo médio |
| Custo médio | Seu valor mínimo coincide com o preço |

Podemos expressar essa condição de forma compacta como $P = \min(CMe)$, em que $P$ representa o preço e $CMe$ o custo médio. Essa igualdade entre o preço e o mínimo do custo médio é o traço definidor do equilíbrio de longo prazo nesse tipo de estrutura de mercado. Note que a condição $P = \min(CMe)$ resume todo o resultado apresentado: basta que o preço se iguale ao ponto mais baixo da curva de custo médio para que o equilíbrio de longo prazo fique caracterizado.

## Espaços vetoriais

Um dos conceitos centrais no estudo de espaços vetoriais é a noção de independência linear. Ela permite distinguir conjuntos de vetores que carregam informação essencial sobre o espaço daqueles que são redundantes.

- Um conjunto de vetores é linearmente independente quando a única combinação linear deles que dá o vetor nulo tem todos os coeficientes nulos.
- Em símbolos, se $a_1 v_1 + a_2 v_2 + \cdots + a_n v_n = 0$ implica $a_1 = a_2 = \cdots = a_n = 0$, o conjunto $\{v_1, v_2, \ldots, v_n\}$ é linearmente independente.

A independência linear está diretamente ligada a outra ferramenta fundamental: o estudo de transformações lineares entre espaços vetoriais. Para uma transformação linear, dois subespaços merecem destaque, o núcleo e a imagem.

- O teorema do núcleo e da imagem diz que a dimensão do domínio é a soma das dimensões do núcleo e da imagem.
- Em notação, se $T: V \to W$ é linear, então $\dim(V) = \dim(\ker T) + \dim(\operatorname{Im} T)$.

Esse resultado conecta a estrutura interna do domínio com o comportamento da transformação, mostrando como a independência linear e as dimensões dos subespaços se complementam na análise de espaços vetoriais.

## Concorrência perfeita

A concorrência perfeita serve como referência para avaliar a eficiência dos mercados, pois seu resultado tem uma propriedade de bem-estar importante.

- O equilíbrio competitivo maximiza o excedente total quando não há externalidades.
- O excedente total é a soma do excedente do consumidor com o excedente do produtor, medidos em relação ao preço e à quantidade de equilíbrio.

A intuição desse resultado vem da igualdade entre preço e custo marginal no equilíbrio, $P = CMg$, que garante que a última unidade trocada vale exatamente o que custa produzi-la. Se a quantidade fosse menor que a de equilíbrio, unidades adicionais gerariam benefício maior que o custo, e o excedente total poderia crescer. Se a quantidade fosse maior, unidades extras custariam mais do que valem, reduzindo o excedente total. Assim, quando não há externalidades, nenhuma alocação alternativa supera o equilíbrio competitivo em termos de excedente total.

## Autovalores e autovetores

Nesta seção estudamos os conceitos fundamentais de autovalores e autovetores, que aparecem em praticamente todas as aplicações de álgebra linear. Começamos pela definição central. Um autovetor de $A$ é um vetor não nulo $v$ tal que $Av = \lambda v$ para algum escalar $\lambda$, chamado autovalor. Note que a condição de não nulidade é essencial: o vetor nulo satisfaria $A \cdot 0 = \lambda \cdot 0$ para qualquer $\lambda$, e por isso não carrega informação útil sobre a matriz. A equação $Av = \lambda v$ diz que a ação de $A$ sobre $v$ apenas estica ou comprime o vetor, sem mudar sua direção, e o fator de escala é precisamente $\lambda$. A tabela a seguir resume os três resultados principais desta seção.

| Propriedade | Enunciado |
|---|---|
| Definição | Um autovetor de $A$ é um vetor não nulo $v$ tal que $Av = \lambda v$ para algum escalar $\lambda$, chamado autovalor. |
| Autovalores reais | Toda matriz simétrica real tem apenas autovalores reais. |
| Soma dos autovalores | A soma dos autovalores de uma matriz, contados com multiplicidade, é igual ao seu traço. |

Vale comentar cada linha da tabela. A primeira linha é a definição que usaremos em todos os cálculos daqui em diante. A segunda linha é uma garantia forte sobre as matrizes simétricas reais: como os autovalores são reais, não precisamos nos preocupar com escalares complexos ao trabalhar com esse tipo de matriz. A terceira linha conecta os autovalores a um invariante já conhecido, o traço, e a exigência de contar com multiplicidade significa que cada autovalor entra na soma tantas vezes quanto indicar sua multiplicidade como raiz do polinômio característico. Em resumo, a definição de autovetor e autovalor fornece a linguagem, enquanto as duas propriedades seguintes descrevem comportamentos importantes que exploraremos nas próximas seções.
