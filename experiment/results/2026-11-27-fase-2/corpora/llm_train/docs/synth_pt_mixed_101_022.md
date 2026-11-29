## Derivada

A derivada é um dos conceitos centrais do cálculo e pode ser definida por meio de um limite. De acordo com a definição formal, a derivada de $f$ em $a$ é o limite da razão $\frac{f(a+h) - f(a)}{h}$ quando $h$ tende a zero. Essa razão mede a variação média da função entre $a$ e $a+h$, e o limite captura a ideia de variação instantânea no ponto $a$. Para trabalhar com derivadas de funções mais elaboradas, utilizamos regras de derivação que evitam recalcular limites a cada vez. A tabela a seguir organiza os três resultados fundamentais que estudaremos nesta seção.

| Resultado | Enunciado |
|---|---|
| Definição de derivada | A derivada de $f$ em $a$ é o limite da razão $\frac{f(a+h) - f(a)}{h}$ quando $h$ tende a zero. |
| Regra do produto | A derivada do produto $f \cdot g$ é $f' \cdot g + f \cdot g'$. |
| Derivada da exponencial | A derivada de $e^x$ é a própria função $e^x$. |

A regra do produto merece atenção especial, pois é comum que o estudante suponha, incorretamente, que a derivada de um produto seja o produto das derivadas. O enunciado correto diz que a derivada de $f \cdot g$ é $f' \cdot g + f \cdot g'$, ou seja, cada fator é derivado enquanto o outro permanece, e os dois resultados são somados. Já a derivada da exponencial natural tem um caráter notável: a derivada de $e^x$ é a própria função $e^x$. Isso significa que a função $e^x$ é invariante sob a operação de derivação, o que a torna única entre as funções elementares e explica sua presença constante em modelos de crescimento. Em resumo, a definição via limite fundamenta todo o estudo, enquanto a regra do produto e a derivada de $e^x$ são ferramentas práticas que decorrem dela.

## Espaços vetoriais

Para caracterizar um subespaço vetorial, é preciso verificar três condições fundamentais. Primeiro, o conjunto deve conter o vetor nulo. Em segundo lugar, ele deve ser fechado para a operação de soma, ou seja, a soma de dois vetores do conjunto ainda pertence ao conjunto. Em terceiro lugar, ele deve ser fechado para a multiplicação por escalar, de modo que o produto de um vetor do conjunto por um escalar qualquer também permaneça no conjunto. Essas três condições podem ser resumidas simbolicamente. Se $W$ é um subconjunto de um espaço vetorial $V$, exigimos que

$$0 \in W, \quad u + v \in W, \quad \alpha u \in W$$

para todos $u, v \in W$ e todo escalar $\alpha$. Quando o espaço vetorial possui dimensão finita, surge uma questão natural sobre suas bases: será que bases diferentes podem ter quantidades diferentes de vetores? A resposta é negativa. Todas as bases de um espaço vetorial de dimensão finita têm o mesmo número de elementos. Esse número comum é justamente o que chamamos de dimensão do espaço. Assim, a dimensão é um invariante do espaço: não importa qual base escolhemos para descrevê-lo, o número de vetores dessa base será sempre o mesmo.

## Inflação

A inflação pode ser compreendida a partir de diferentes origens, e uma delas é o excesso de demanda. A inflação de demanda surge quando a demanda agregada cresce mais que a capacidade de produção, de modo que os preços tendem a subir porque os compradores disputam bens e serviços que a economia não consegue expandir na mesma velocidade. Nem toda pressão inflacionária, porém, vem do lado da demanda. Um choque de oferta, como a alta do petróleo, pode elevar a inflação e reduzir o produto ao mesmo tempo, pois o encarecimento de um insumo fundamental empurra os custos de produção para cima enquanto a atividade econômica se contrai. Esse tipo de episódio ilustra como a inflação e o nível de produto podem se mover em direções opostas quando a origem do problema está nos custos. Para analisar esses fenômenos, a política monetária trabalha com um conceito central: a taxa de juros real, que é aproximadamente a taxa nominal menos a inflação esperada, ou seja, $r \approx i - \pi^e$. Essa medida importa porque o que afeta as decisões de consumo e investimento não é apenas o juro observado nos contratos, mas o ganho efetivo de poder de compra depois de descontada a perda provocada pela inflação antecipada pelos agentes. Ao conectar esses elementos, percebe-se que o diagnóstico da inflação exige distinguir se a pressão vem de demanda agregada aquecida ou de choques de oferta, e que a taxa de juros real, obtida pela diferença entre a taxa nominal e a inflação esperada, é a variável relevante para orientar as escolhas dos agentes e as decisões de política econômica diante de cada situação.

## Termodinâmica

A termodinâmica nos fornece princípios fundamentais sobre o comportamento do calor e das máquinas térmicas. O primeiro deles diz respeito à direção natural dos processos térmicos: o calor flui espontaneamente do corpo mais quente para o mais frio. Esse fluxo espontâneo ocorre sempre nessa direção, sem que seja necessário qualquer trabalho externo para provocá-lo. A partir dessa ideia, podemos analisar o rendimento das máquinas térmicas. Considere uma máquina que opera entre duas temperaturas, uma fonte quente a $T_Q$ e uma fonte fria a $T_F$. O rendimento é definido por

$$\eta = \frac{W}{Q_Q} = \frac{Q_Q - Q_F}{Q_Q} = 1 - \frac{Q_F}{Q_Q},$$

em que $Q_Q$ é o calor retirado da fonte quente, $Q_F$ é o calor rejeitado à fonte fria e $W$ é o trabalho realizado. A máquina de Carnot, operando de forma reversível entre essas mesmas duas temperaturas, estabelece o limite máximo possível de rendimento. Assim, nenhuma máquina térmica operando entre duas temperaturas tem rendimento maior que o da máquina de Carnot. Para a máquina de Carnot, vale a relação

$$\eta_C = 1 - \frac{T_F}{T_Q},$$

com as temperaturas medidas em kelvins. Qualquer máquina real, por operar de modo menos que reversível, fica necessariamente abaixo desse limite. Outro conceito importante é o da transformação adiabática. Em uma transformação adiabática não há troca de calor com o ambiente. Isso significa que, durante esse tipo de processo, o sistema não recebe nem cede calor às suas vizinhanças, de modo que $Q = 0$ ao longo da transformação.
