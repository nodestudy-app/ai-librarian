## Probabilidade condicional

A probabilidade condicional aparece com frequência em situações práticas, e é essencial interpretá-la corretamente para evitar erros de raciocínio. Um exemplo importante vem dos testes diagnósticos, em que a direção do condicionamento faz toda a diferença. A tabela a seguir organiza os conceitos envolvidos.

| Conceito | Interpretação | Formulação em probabilidades |
|---|---|---|
| Sensibilidade | Probabilidade de resultado positivo dado que a pessoa tem a doença | $P(\text{positivo} \mid \text{doença})$ |
| Confusão entre condicionais | Trocar $P(A \mid B)$ por $P(B \mid A)$ | Falácia do promotor |

A sensibilidade mede, portanto, a capacidade do teste de detectar a doença em quem realmente a possui, sendo expressa por $P(\text{positivo} \mid \text{doença})$. Em geral, $P(A \mid B)$ é diferente de $P(B \mid A)$, de modo que a ordem do condicionamento altera o valor da probabilidade. Confundir as duas quantidades é um erro clássico conhecido como falácia do promotor, nome que remete a contextos judiciais em que essa confusão pode levar a conclusões equivocadas. Assim, tanto na interpretação de um teste diagnóstico quanto na análise de argumentos probabilísticos, é fundamental verificar sempre qual evento está conditionado a qual, pois inverter essa relação compromete a validade da conclusão.

## Regressão linear

A regressão linear simples estuda a relação entre uma variável explicativa $x$ e uma variável resposta $y$ por meio de uma reta ajustada aos dados. Nesse contexto, uma quantidade central para avaliar a qualidade do ajuste é o coeficiente de determinação, denotado por $R^2$. Na regressão simples, o $R^2$ é o quadrado do coeficiente de correlação entre $x$ e $y$. Assim, se $r$ é o coeficiente de correlação entre as duas variáveis, temos $R^2 = r^2$. Essa relação mostra que, no caso de uma única variável explicativa, a medida de ajuste do modelo decorre diretamente da associação linear entre $x$ e $y$. Como o quadrado de um número real é sempre não negativo, o $R^2$ resultante reflete a intensidade dessa associação linear elevada ao quadrado, ligando o coeficiente de correlação ao coeficiente de determinação do modelo ajustado.

## Probabilidade condicional

A probabilidade condicional é a ferramenta central para atualizar nossas crenças quando obtemos novas informações, e o teorema de Bayes é o resultado que organiza essa atualização de forma sistemática. O teorema estabelece que, para eventos $A$ e $B$, a probabilidade condicional $P(A|B)$ pode ser escrita como $P(B|A) \cdot P(A)$ dividido por $P(B)$. Isso significa que a probabilidade de $A$ dado $B$ combina a verossimilhança de $B$ sob $A$ com a probabilidade a priori de $A$, normalizada por $P(B)$. A tabela a seguir resume os dois pontos essenciais desta seção.

| Aspecto | Conteúdo |
|---|---|
| Teorema de Bayes | Escreve $P(A|B)$ como $P(B|A) \cdot P(A)$ dividido por $P(B)$. |
| Testes e doenças raras | Quando a doença é rara, até um teste com alta sensibilidade e especificidade pode ter a maioria dos positivos falsos. |

O segundo ponto merece atenção especial, pois contraria a intuição de muitas pessoas. Quando a doença é rara, o número de indivíduos doentes é pequeno, e mesmo um teste com alta sensibilidade e especificidade pode produzir a maioria dos positivos falsos. Esse fenômeno decorre diretamente da estrutura do teorema de Bayes, já que a probabilidade a priori baixa da doença pesa fortemente no cálculo de $P(A|B)$. Assim, interpretar corretamente um resultado positivo exige sempre considerar a frequência da condição na população.

## Números complexos

Começamos lembrando que a unidade imaginária $i$ satisfaz

$$i^2 = -1.$$

Essa relação é o fundamento de todo o cálculo com números complexos, pois permite tratar $i$ como uma quantidade cujo quadrado é negativo. Considere agora um polinômio com coeficientes reais. Se $z = a + bi$ é raiz desse polinômio e $z$ não é real, então o conjugado $\bar{z} = a - bi$ também é raiz. Para ver isso, seja $p(x) = a_n x^n + \cdots + a_1 x + a_0$, com todos os coeficientes $a_k$ reais. Substituindo $z$ e tomando o conjugado, obtemos

$$\overline{p(z)} = \overline{a_n z^n + \cdots + a_1 z + a_0} = a_n \bar{z}^{\,n} + \cdots + a_1 \bar{z} + a_0 = p(\bar{z}),$$

pois o conjugado de uma soma e de um produto se distribui sobre as parcelas e os fatores, e o conjugado de cada coeficiente real é ele mesmo. Como $z$ é raiz, $p(z) = 0$, e o conjugado de zero é zero, de modo que $p(\bar{z}) = 0$. Concluímos que as raízes complexas não reais de um polinômio de coeficientes reais aparecem em pares conjugados.
