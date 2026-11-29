## Espaços vetoriais

Para estudar transformações lineares e estruturas de espaços vetoriais, três noções fundamentais se conectam: o núcleo de uma transformação, a independência linear e a dimensão de um espaço. A primeira delas diz respeito ao comportamento de uma transformação linear em relação ao vetor nulo. O núcleo de uma transformação linear é o conjunto dos vetores levados ao vetor nulo. Em símbolos, se $T: V \to W$ é linear, seu núcleo reúne exatamente os vetores $v \in V$ tais que $T(v) = 0$. A segunda noção envolve combinações lineares. Um conjunto de vetores é linearmente independente quando a única combinação linear deles que dá o vetor nulo tem todos os coeficientes nulos. Isso significa que, se $a_1 v_1 + a_2 v_2 + \cdots + a_n v_n = 0$, então necessariamente $a_1 = a_2 = \cdots = a_n = 0$. A terceira noção organiza a estrutura dos espaços de dimensão finita. Todas as bases de um espaço vetorial de dimensão finita têm o mesmo número de elementos, chamado dimensão. Assim, a dimensão é uma característica do próprio espaço, e não de uma base escolhida. A tabela a seguir resume essas três noções e como elas se articulam.

| Noção | Enunciado | Papel no estudo |
|---|---|---|
| Núcleo | Conjunto dos vetores levados ao vetor nulo pela transformação linear | Descreve o que a transformação "anula" |
| Independência linear | A única combinação linear que dá o vetor nulo tem todos os coeficientes nulos | Garante que nenhum vetor do conjunto é combinação dos demais |
| Dimensão | Número de elementos comum a todas as bases de um espaço de dimensão finita | Mede o "tamanho" do espaço vetorial |

Observe que a independência linear é a propriedade que as bases satisfazem, e a dimensão quantifica quantos vetores uma base deve ter. Já o núcleo conecta o estudo de transformações lineares ao espaço de partida, identificando os vetores que se transformam no vetor nulo.

## Teoria dos jogos

A teoria dos jogos analisa situações em que o resultado para cada participante depende não apenas de suas próprias decisões, mas também das escolhas dos demais jogadores. Nesse contexto, dois conceitos merecem destaque. O primeiro é o de ameaça não crível. Uma ameaça é dita não crível quando o jogador que a formulou não teria interesse em cumpri-la caso chegasse efetivamente a hora de fazê-lo. Em outras palavras, trata-se de uma declaração que só funciona como instrumento de negociação se for levada a sério, mas que, no momento da execução, o próprio ameaçador preferiria abandonar. Por isso, adversários racionais tendem a desconsiderar tais ameaças ao tomar suas decisões. O segundo conceito é o de estratégia estritamente dominante. Uma estratégia é estritamente dominante quando rende mais que qualquer outra estratégia disponível ao jogador, seja qual for a escolha dos demais. Isso significa que, confrontando as opções possíveis, essa estratégia produz um resultado superior ao de cada alternativa, independentemente do comportamento dos outros participantes. Quando um jogador dispõe de uma estratégia com essa propriedade, sua escolha torna-se evidente, pois não há cenário em que outra opção lhe seja mais vantajosa. Esses dois conceitos ilustram como a teoria dos jogos avalia a consistência das promessas e a racionalidade das escolhas estratégicas.

## Ácidos e bases

A acidez de uma solução é medida por meio do pH, que é definido como o logaritmo negativo, na base dez, da concentração de íons H⁺. Em notação matemática, escrevemos $\text{pH} = -\log_{10}[\text{H}^+]$. Essa definição faz com que o pH seja um número que diminui quando a concentração de íons H⁺ aumenta. De modo análogo, o pOH está relacionado à concentração de íons OH⁻ na solução. Em uma solução aquosa, o pH e o pOH não são independentes entre si, pois existe uma relação fixa entre eles quando a temperatura é de 25 °C. A tabela a seguir resume essas duas informações fundamentais.

| Grandeza | Definição ou relação | Condição |
| --- | --- | --- |
| pH | Logaritmo negativo, na base dez, da concentração de íons H⁺ | Sem condição especial |
| pH + pOH | A soma vale 14 | Solução aquosa a 25 °C |

Observe que a definição do pH envolve a concentração de íons H⁺ e vale em qualquer situação, enquanto a soma entre pH e pOH é uma relação que se aplica especificamente a soluções aquosas a 25 °C. Assim, conhecendo o pH de uma solução aquosa nessa temperatura, é possível obter diretamente o pOH correspondente pela relação $\text{pH} + \text{pOH} = 14$.

## Espaços vetoriais

Nesta seção, estudamos dois resultados fundamentais sobre espaços vetoriais e transformações lineares entre eles. O primeiro é o teorema do núcleo e da imagem, que relaciona as dimensões dos subespaços associados a uma transformação linear. O segundo é a noção de posto de uma matriz, que mede quantas colunas dessa matriz são efetivamente independentes. A tabela a seguir organiza esses dois fatos lado a lado, para facilitar a comparação.

| Resultado | Enunciado |
| --- | --- |
| Teorema do núcleo e da imagem | A dimensão do domínio é a soma das dimensões do núcleo e da imagem. |
| Posto de uma matriz | O posto é o número máximo de colunas linearmente independentes. |

Observe que o teorema do núcleo e da imagem pode ser escrito de forma compacta como $\dim(\text{domínio}) = \dim(\text{núcleo}) + \dim(\text{imagem})$. Já o posto de uma matriz $A$, denotado por $\text{posto}(A)$, conta quantas colunas de $A$ podem ser escolhidas de modo que nenhuma delas seja combinação linear das demais. Em outras palavras, se $A$ tem $n$ colunas, o posto é o maior $k$ tal que existem $k$ colunas linearmente independentes em $A$. Esses dois resultados se complementam: o teorema do núcleo e da imagem descreve como as dimensões se distribuem entre núcleo e imagem, enquanto o posto quantifica a independência linear das colunas de uma matriz.
