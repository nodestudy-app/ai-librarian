# Protocolo ético: o que é livre, o que passa por CEP, e a ordem das coisas

Este documento **não é parecer**. Quem decide se a coleta com participantes pode ocorrer é o Comitê de Ética em Pesquisa (CEP) da instituição do pesquisador responsável. As normas abaixo têm data; confirme a vigência com o CEP antes de protocolar.

## 1. O que não passa por CEP (e por isso começa na semana um)

- **Corpus sintético** (`python -m ai_librarian corpus`): texto gerado a partir de esqueletos declarados por nós. Nenhum participante.
- **Âncoras públicas** MultiHop-RAG, QASPER, Wiki-727K, WIKI-50 e Choi (o registro de `ai_librarian/eval/anchors.py`, lido em `eval/anchors/README.md`): releases de terceiros, texto humano já publicado sob licença própria, sem participante nosso.
- **O instrumento de 26 itens** (`eval/instrument/`): quatro documentos originais escritos para a avaliação e perguntas escritas pelos autores.
- **Resultados agregados** de qualquer braço sobre o acima.

Nada disso identifica pessoa alguma. O núcleo da pesquisa (E1, E2 e a parte pública de E3) roda inteiro aqui.

## 2. O que passa por CEP (e fica travado até o parecer)

- As **100-200 perguntas formuladas por estudantes reais** (teste ecológico da proposta).
- **Qualquer transcript, pergunta, avaliação ou log de um sistema em produção**, mesmo "anonimizado": conteúdo de conversa de aluno é dado pessoal, frequentemente reidentificável, e fica fora do repositório e do acesso dos pesquisadores sem autorização expressa e por escrito.

Regra operacional: `data/human/` existe, está vazio e **continua vazio** até o parecer de aprovação. Depois do parecer, o dado aprovado vive **fora do git**, em armazenamento com chave própria e acesso nominal; o repositório recebe só resultados agregados, e só se o TCLE e o parecer permitirem. O `README.md` dentro da pasta é a prova, para nós e para o CEP, de que a decisão de coletar depois foi tomada de propósito.

**Dado coletado antes do parecer não se aproveita.** Não colete perguntas de estudantes "para adiantar": as que já estiverem no banco ficam queimadas para a pesquisa.

## 3. Base normativa (citar; a interpretação é do CEP)

- **Resolução CNS nº 510/2016**: pesquisa em ciências humanas e sociais cujos procedimentos envolvem dados diretamente obtidos com participantes. É a que rege perguntas de estudantes sobre material de estudo.
- **Resolução CNS nº 466/2012**: a norma geral; o CEP indica qual prevalece para o desenho final.
- **Plataforma Brasil**: o protocolo é submetido lá, pelo pesquisador responsável, e segue ao CEP da instituição (e à CONEP quando a área temática exigir).
- **Carta Circular nº 183/2017/CONEP/CNS/MS**: vinculação do pesquisador e das instituições ao CEP.
- **Lei nº 13.709/2018 (LGPD)**: base legal e minimização para qualquer dado pessoal; nenhum dado pessoal identificável é apresentado ou publicado sem autorização escrita e base legal.

## 4. Pesquisador responsável (PI)

A pesquisa com participantes entra na Plataforma Brasil por pesquisador com **vínculo institucional docente**. Os dois autores são pares e alunos: o trabalho intelectual é deles, a assinatura de responsável é de um docente da FGV vinculado ao projeto. Isso não é autoria técnica e não muda a ordem de autores; é responsabilidade ética, e por isso tem linha própria em `AUTHORS.md`. Conseguir o docente **depois** de o projeto andar é o atraso que ninguém coloca no cronograma; registre o nome antes de E3 começar.

## 5. TCLE (e assentimento), o que precisa conter

Justificativa e objetivos em linguagem acessível; procedimentos (o que o estudante faz: formula perguntas sobre um documento sintético); **riscos e benefícios**, e "não há risco" é sinal de TCLE mal escrito (há ao menos constrangimento e quebra de sigilo); garantia de sigilo e de como o dado é guardado e por quanto tempo; liberdade de recusar e de sair a qualquer momento sem prejuízo; ressarcimento e indenização; contato do pesquisador e do CEP; duas vias, uma com o participante. **Menor de idade**: TCLE do responsável mais Termo de Assentimento do próprio estudante. O público-alvo inclui estudantes de ENEM e a idade não é coletada, então a hipótese de participante menor não pode ser descartada por padrão; o protocolo precisa tratá-la.

## 6. O que o corte compra

Se o CEP negar ou atrasar, E1 e E2 e a metade pública de E3 continuam publicáveis sem tocar no bloco humano. A queda sintético-humano se mede primeiro nas âncoras públicas; o teste ecológico é acréscimo, não pré-requisito. Foi por isso que o desenho separou os dois desde a proposta.

## 7. Publicação

NeurIPS, ICLR e ICML pedem, no checklist do paper, declaração de aprovação ética/IRB e de consentimento para dados com participantes, e licença de cada asset usado. Este protocolo e `eval/anchors/README.md` são as fontes dessas respostas.
