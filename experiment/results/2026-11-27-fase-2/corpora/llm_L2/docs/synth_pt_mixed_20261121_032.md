## Derivada

A derivada é um dos conceitos centrais do cálculo, e algumas regras fundamentais aparecem com grande frequência nas aplicações. Nesta seção, organizamos duas dessas informações importantes em uma tabela para facilitar a consulta.

| Resultado | Enunciado |
|---|---|
| Derivada da exponencial | A derivada de $e^x$ é a própria função $e^x$. |
| Regra da cadeia | A derivada de $f(g(x))$ é $f'(g(x)) \cdot g'(x)$. |

O primeiro resultado mostra que a função $e^x$ é invariante sob a derivada, ou seja, $\frac{d}{dx} e^x = e^x$. Essa propriedade torna a exponencial uma função notável no estudo das derivadas. O segundo resultado, conhecido como regra da cadeia, permite derivar funções compostas. Se temos uma função $f$ aplicada a uma função $g$, a derivada do composto $f(g(x))$ é obtida multiplicando-se a derivada de $f$ avaliada em $g(x)$ pela derivada de $g$ avaliada em $x$, isto é, $f'(g(x)) \cdot g'(x)$. Essas duas informações se conectam naturalmente: a regra da cadeia pode ser combinada com a derivada de $e^x$ quando a exponencial aparece como função externa em uma composição, pois a derivada de $e^{g(x)}$ segue diretamente da aplicação da regra da cadeia com $f$ sendo a exponencial.

## Ácidos e bases

O estudo dos ácidos e bases em solução aquosa envolve grandezas que descrevem a acidez e a basicidade do meio. Uma relação fundamental conecta essas grandezas: a 25 °C, a soma do pH e do pOH de uma solução aquosa é 14. Essa relação permite converter um valor no outro sem necessidade de medições adicionais. A tabela a seguir organiza as relações essenciais apresentadas nesta seção.

| Relação | Enunciado | Utilidade |
| --- | --- | --- |
| Soma pH + pOH | A 25 °C, a soma do pH e do pOH de uma solução aquosa é 14. | Determinar o pOH a partir do pH, e vice-versa. |
| Equação de Henderson-Hasselbalch | A equação de Henderson-Hasselbalch dá o pH de um tampão como pKa mais o logaritmo da razão entre base conjugada e ácido. | Calcular o pH de soluções tampão. |

A equação de Henderson-Hasselbalch merece destaque, pois dá o pH de um tampão como pKa mais o logaritmo da razão entre base conjugada e ácido, ou seja, $\text{pH} = \text{p}K_a + \log\left(\frac{[\text{base}]}{[\text{ácido}]}\right)$. Assim, enquanto a soma do pH e do pOH em 14 vale para qualquer solução aquosa a 25 °C, a equação de Henderson-Hasselbalch é específica para sistemas tampão. Dominar essas duas relações é essencial para os cálculos que seguem no curso.

## Derivada

Um resultado fundamental do cálculo diz respeito ao comportamento de uma função derivável nos seus pontos de extremo locais. Quando a função atinge um máximo ou mínimo local em um ponto do interior do seu domínio, a derivada nesse ponto é zero. Esse fato pode ser organizado da seguinte maneira:

| Situação | Tipo de ponto | Valor da derivada |
| --- | --- | --- |
| Ponto de máximo local no interior do domínio | Interior do domínio de uma função derivável | Zero |
| Ponto de mínimo local no interior do domínio | Interior do domínio de uma função derivável | Zero |

A tabela deixa claro que a condição de anulação da derivada vale tanto para máximos quanto para mínimos locais, desde que o ponto esteja no interior do domínio e a função seja derivável nele. Em outras palavras, a derivada se anula exatamente nesses pontos de extremo local interiores, o que fornece um critério prático para procurá-los: basta resolver a equação em que a derivada é igualada a zero.

## Ácidos e bases

Os ácidos podem ser classificados de acordo com a extensão de sua ionização em meio aquoso. Um ácido forte se ioniza quase completamente em água, o que significa que praticamente todas as suas moléculas se separam em íons quando dissolvidas. Essa ionização praticamente completa faz com que ácidos fortes produzam concentrações elevadas de íons hidrônio em solução, e é por isso que a força de um ácido está diretamente ligada ao seu comportamento em água. A escala de pH permite expressar de forma prática a acidez ou basicidade de uma solução, sendo definida em termos da concentração de íons hidrônio por meio da expressão $pH = -\log[H_3O^+]$. A temperatura de referência usual para essa escala é de 25 °C, condição em que os valores de pH são normalmente comparados. A 25 °C, uma solução neutra tem pH 7. Valores abaixo de 7, nessa mesma temperatura, correspondem a soluções ácidas, enquanto valores acima de 7 correspondem a soluções básicas. Assim, quando um ácido forte se ioniza quase completamente em água, a concentração de íons hidrônio resultante torna o pH da solução menor que 7, afastando-a da neutralidade. A relação entre a ionização do ácido e o valor do pH obtido é, portanto, o elo central entre esses dois conceitos.
