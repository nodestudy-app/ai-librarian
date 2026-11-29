## Derivada

A função exponencial $e^x$ possui uma propriedade notável no estudo do cálculo: sua derivada é a própria função $e^x$. Podemos justificar esse fato a partir da definição de derivada. Aplicando o limite da razão incremental à função $f(x) = e^x$, obtemos:

$$\frac{d}{dx}e^x = \lim_{h \to 0} \frac{e^{x+h} - e^x}{h} = e^x \lim_{h \to 0} \frac{e^h - 1}{h} = e^x$$

O último passo usa o limite fundamental $\lim_{h \to 0} \frac{e^h - 1}{h} = 1$, que decorre da definição do número $e$ como base da exponencial cuja taxa de crescimento unitário é exatamente um. Assim, concluímos que a derivada de $e^x$ é a própria função $e^x$, ou seja:

$$\frac{d}{dx}e^x = e^x$$

Essa característica torna a função exponencial natural única entre as funções elementares, sendo a razão pela qual ela aparece com tanta frequência em modelos de crescimento e decaimento.

## Lógica proposicional

A lógica proposicional oferece ferramentas fundamentais para raciocinar sobre proposições e suas relações. Neste texto, reunimos três noções centrais: a contrapositiva, o conceito de tautologia e a regra de inferência conhecida como modus ponens. A tabela a seguir organiza essas três noções, indicando a notação envolvida e o que cada uma afirma.

| Noção | Notação | Enunciado |
| --- | --- | --- |
| Contrapositiva | $\neg q \rightarrow \neg p$ | A contrapositiva de $p \rightarrow q$ é $\neg q \rightarrow \neg p$, e as duas são equivalentes. |
| Tautologia | fórmula sempre verdadeira | Uma tautologia é uma fórmula verdadeira para qualquer valoração de suas variáveis. |
| Modus ponens | de $p$ e $p \rightarrow q$, deduz-se $q$ | O modus ponens deduz $q$ a partir de $p$ e de $p \rightarrow q$. |

Comecemos pela contrapositiva. Dada uma implicação da forma $p \rightarrow q$, sua contrapositiva é a fórmula $\neg q \rightarrow \neg p$, obtida trocando as posições das variáveis e negando ambas. Essas duas fórmulas são equivalentes, o que significa que podem ser substituídas uma pela outra em qualquer contexto. O conceito de tautologia descreve um tipo especial de fórmula: uma tautologia é uma fórmula verdadeira para qualquer valoração de suas variáveis. Assim, independentemente dos valores atribuídos às variáveis proposicionais, o valor da fórmula permanece verdadeiro. Por fim, o modus ponens é uma regra de inferência: a partir de $p$ e de $p \rightarrow q$, ele deduz $q$. Essa regra conecta-se naturalmente às noções anteriores, pois permite construir argumentos cuja validade pode ser examinada com os conceitos de implicação e de tautologia aqui apresentados.

## Leis de Newton

As leis de Newton constituem a base da mecânica clássica e descrevem a relação entre forças e movimento. Nesta seção, destacamos duas delas: a segunda e a terceira leis.

- A segunda lei de Newton diz que a força resultante é igual à massa vezes a aceleração, ou seja, $F_R = m \cdot a$.
- Pela terceira lei de Newton, a toda ação corresponde uma reação de mesmo módulo e sentido oposto, aplicada em outro corpo.

A segunda lei permite calcular a aceleração adquirida por um corpo quando conhecemos a força resultante que atua sobre ele e a sua massa. Assim, quanto maior a força resultante, maior a aceleração; quanto maior a massa, menor a aceleração para uma mesma força. Já a terceira lei mostra que as forças sempre aparecem em pares. Quando um corpo A exerce uma força sobre um corpo B, o corpo B exerce sobre A uma força de mesma intensidade, na direção oposta. É importante notar que ação e reação se aplicam a corpos diferentes, e por isso não se cancelam mutuamente. Compreender essas duas leis juntos é essencial: enquanto a segunda lei descreve o efeito das forças sobre um único corpo, a terceira descreve a interação entre dois corpos.

## Derivada

O conceito de derivada está entre os mais importantes do cálculo, e algumas de suas propriedades fundamentais merecem destaque. Em primeiro lugar, vale lembrar que toda função derivável em um ponto é contínua nesse ponto. É importante notar, porém, que a recíproca é falsa: a continuidade em um ponto não garante a derivabilidade nele, como mostra o exemplo da função $|x|$ em zero, que é contínua nesse ponto, mas não é derivável nele. Quanto ao cálculo efetivo de derivadas, uma das regras mais úteis é a regra da potência: a derivada de $x^n$ é $n \cdot x^{n-1}$. Essa regra permite obter rapidamente a derivada de potências inteiras da variável independente, sem necessidade de recorrer à definição por limites a cada cálculo. Outra ferramenta essencial é a regra da cadeia, que trata da derivada de funções compostas. Segundo essa regra, a derivada de $f(g(x))$ é $f'(g(x)) \cdot g'(x)$. Em outras palavras, deriva-se a função externa avaliada na função interna e multiplica-se o resultado pela derivada da função interna. Essas três ideias se complementam no estudo da derivada. A relação entre derivabilidade e continuidade esclarece o que a existência da derivada implica e o que ela não implica, enquanto as regras da potência e da cadeia fornecem instrumentos práticos para calcular derivadas em situações variadas. Dominar esses resultados é um passo fundamental para avançar no estudo do cálculo diferencial e aplicar a derivada em problemas de análise de funções.
