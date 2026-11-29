## Teorema fundamental do cálculo

O teorema fundamental do cálculo estabelece a conexão entre os dois grandes objetos do cálculo: a derivada e a integral. Para compreender essa conexão, começamos com a noção de primitiva.

- Uma primitiva de $f$ é qualquer função cuja derivada é $f$.
- Duas primitivas da mesma função em um intervalo diferem por uma constante.
- Se $f$ é contínua e $g$ é derivável, a derivada da integral de $f$ de $a$ até $g(x)$ é $f(g(x)) \cdot g'(x)$.

A primeira afirmação mostra que derivar e integrar são operações inversas: encontrar uma primitiva de $f$ significa procurar uma função que, ao ser derivada, devolve exatamente $f$. Assim, se $F'(x) = f(x)$, dizemos que $F$ é uma primitiva de $f$. A segunda afirmação explica por que costumamos falar em "a" primitiva de uma função, embora existam infinitas delas. Se $F$ e $G$ são ambas primitivas de $f$ em um mesmo intervalo, então $G(x) = F(x) + C$ para alguma constante $C$. Isso acontece porque a diferença $G - F$ tem derivada nula, e apenas funções constantes possuem derivada nula em um intervalo. Por isso, basta conhecer uma primitiva para conhecer todas as demais, bastando somar uma constante arbitrária. A terceira afirmação é a chamada regra de Newton-Leibniz para derivadas de integrais com limite superior variável, também conhecida como regra da cadeia para integrais. Ela diz que, se $g$ é derivável e $f$ é contínua, então a função $x \mapsto \int_a^{g(x)} f(t)\,dt$ é derivável, e sua derivada é $f(g(x)) \cdot g'(x)$. Em particular, quando $g(x) = x$, recuperamos o resultado de que a derivada da integral de $f$ de $a$ até $x$ é simplesmente $f(x)$, mostrando que a integração desfaz a derivação.

## Fotossíntese

A fotossíntese é o processo pelo qual os organismos fotossintetizantes produzem seus próprios compostos orgânicos a partir de matérias-primas simples. Nesse processo, a energia da luz é utilizada para converter gás carbônico e água em glicose e oxigênio, sendo a glicose o produto orgânico que armazena a energia captada da luz. De forma resumida, a transformação pode ser representada pela proporção em que seis moléculas de $CO_2$ e seis moléculas de $H_2O$ originam uma molécula de $C_6H_{12}O_6$ e seis moléculas de $O_2$. Para que essa conversão aconteça, a luz precisa ser captada por pigmentos fotossintéticos. A clorofila, principal pigmento envolvido, absorve principalmente luz azul e vermelha e reflete a verde, o que explica a coloração verde característica das plantas. Assim, a energia luminosa aproveitável pela planta corresponde justamente às faixas do espectro que a clorofila consegue absorver. Depois da captação da energia luminosa, o carbono do gás carbônico precisa ser incorporado a moléculas orgânicas. Essa etapa ocorre por meio do ciclo de Calvin, que se realiza no estroma do cloroplasto, o fluido que preenche o interior dessa organela. É no estroma, portanto, que o carbono fixado dá origem aos açúcares produzidos no processo. A tabela a seguir organiza os principais elementos envolvidos na fotossíntese.

| Elemento | Papel no processo | Localização ou característica |
| --- | --- | --- |
| Gás carbônico e água | Reagentes convertidos em glicose e oxigênio | Entram na reação impulsionada pela energia da luz |
| Clorofila | Absorção da energia luminosa | Absorve luz azul e vermelha e reflete a verde |
| Ciclo de Calvin | Fixação do carbono em compostos orgânicos | Ocorre no estroma do cloroplasto |

Em síntese, a luz captada pela clorofila fornece a energia necessária para que o ciclo de Calvin, no estroma do cloroplasto, converta gás carbônico e água em glicose e oxigênio.

## Oferta e demanda

Para entender a formação de preços em um mercado, começamos pela lei da demanda: tudo o mais constante, a quantidade demandada cai quando o preço sobe. Isso significa que a curva de demanda tem inclinação negativa no plano quantidade-preço. Se denotarmos por $Q_d$ a quantidade demandada e por $P$ o preço, podemos escrever, em forma genérica,

$$Q_d = D(P), \quad \text{com } D'(P) < 0.$$

Do outro lado do mercado, os ofertantes reagem aos preços e levam bens ao mercado em determinadas quantidades. A interação entre o que os consumidores desejam comprar e o que os vendedores desejam vender determina o preço de equilíbrio, que é aquele em que a quantidade ofertada é igual à quantidade demandada. Formalmente, o equilíbrio de mercado é o preço $P^*$ que satisfaz

$$Q_o(P^*) = Q_d(P^*).$$

Nesse ponto, não há excesso de oferta nem excesso de demanda, e o mercado tende a se estabilizar em $P^*$. Se o preço estiver acima do equilíbrio, a quantidade ofertada supera a demandada; se estiver abaixo, ocorre o contrário, e as forças de mercado empurram o preço de volta ao nível de equilíbrio. Além do preço, outros fatores influenciam a demanda, como a renda dos consumidores. Um aumento de renda desloca a curva de demanda de um bem normal para a direita, ou seja, para cada nível de preço, os consumidores passam a demandar uma quantidade maior. Em termos da notação anterior, se a renda $R$ aumenta, a função de demanda passa de $Q_d = D(P, R)$ para uma nova curva com valores maiores de $Q_d$ para cada $P$. Consequentemente, o ponto de interseção com a curva de oferta se modifica, e o preço de equilíbrio do mercado se ajusta a essa nova configuração.

## Derivada

A derivada mede a taxa de variação instantânea de uma função, e seu cálculo se apoia em técnicas que permitem diferenciar funções compostas de maneira sistemática. Entre essas técnicas, destaca-se a regra da cadeia, que diz que a derivada de $f(g(x))$ é $f'(g(x)) \cdot g'(x)$. Em outras palavras, deriva-se a função externa avaliada no ponto interno e multiplica-se pelo resultado da derivada da função interna, o que torna possível tratar composições de funções de forma organizada. A derivada também mantém uma relação importante com a continuidade. Toda função derivável em um ponto é contínua nesse ponto, de modo que a existência da derivada garante que a função não apresenta saltos nem quebras ali. Contudo, a recíproca é falsa, como mostra $|x|$ em zero: a função módulo é contínua na origem, mas não é derivável nesse ponto, pois sua derivada à esquerda e à direita de zero não coincidem. Assim, ao estudar derivadas, é essencial dominar a regra da cadeia para lidar com funções compostas e, ao mesmo tempo, ter em mente que continuidade não assegura derivabilidade, embora a derivabilidade sempre implique continuidade.
