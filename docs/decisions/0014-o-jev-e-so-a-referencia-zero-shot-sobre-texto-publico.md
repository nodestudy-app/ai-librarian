# 0014. O Jev é só a referência zero-shot, sobre texto sintético e público, e nunca um professor

Data: 2026-11-20.

## Contexto

A decisão 0007 fixou o Jev zero-shot como a referência fechada do segmentador, com a mesma pergunta e as mesmas métricas do Laya, e a 0012 o deixou fora da fase 1 por dois motivos: uma chave de API que não existia e a leitura do contrato da TypeSafe, que ninguém tinha feito. A leitura agora está feita, sobre os documentos públicos do fornecedor (o Master Customer Agreement e a política de privacidade, lidos em 2026-11-20), e muda uma coisa do desenho.

A cláusula 2.3(b) do acordo proíbe o cliente de usar o serviço ou qualquer saída dele para fazer destilação de modelo, treinar um modelo para imitar a saída do serviço ou desenvolver, ou facilitar o desenvolvimento de, um produto parecido ou concorrente. O acordo não tem cláusula sobre benchmark nem sobre publicar medições, e a política de privacidade diz que o fornecedor não treina em dados de usuário.

## Decisão

O Jev entra como referência zero-shot e como nada mais. Responde à mesma pergunta do S0 sobre as mesmas janelas, em texto sintético e em âncoras públicas registradas, e só a temperatura e o limiar são ajustados no corpus de desenvolvimento, como em todo sinal. O código impõe isso: `satellite fit --scorer jev` só existe para S0 e exige a pergunta; o scorer só é alcançado pelos comandos que leem um corpus sintético ou uma âncora registrada, e nenhum deles lê `data/human/`; cada resposta fica num cache por requisição, e o relatório grava a versão do modelo que respondeu, porque `jev-latest` é um alias que se move e duas versões na mesma execução param a rodada.

O Jev nunca é professor. A 0007 previa um professor maior para o S2, e a cláusula 2.3(b) torna isso um descumprimento do acordo: um rótulo do Jev usado para ajustar o Laya é exatamente treinar um modelo com a saída do serviço. `satellite label` recusa um checkpoint do Jev. O S2 desta fase segue sendo a auto-destilação da 0012, e um professor maior, quando houver, é um modelo aberto.

Nenhum texto de estudante chega ao Jev, em nenhuma forma, como a 0003 e a 0007 já diziam: o bloco humano de E3 continua trancado até o parecer do CEP, e a comparação com o Jev roda só sobre dado que já é público.

## O que esta decisão não resolve

A leitura foi dos documentos públicos, e o acordo que a organização assinou, se houver um, pode diferir deles; quem assinou confere a cláusula 2.3 no documento assinado antes de o número do Jev entrar num texto. O custo por milhão de tokens e o limite de requisições não foram medidos aqui.
