# 0004. Alvo de publicação (NeurIPS / ICLR / ICML) e o que isso impõe ao repositório

Data: 2026-09-16. Estado: aceito.

**Duplo-cego.** As três conferências revisam às cegas. Na submissão, o código vai por link anonimizado (Anonymous GitHub ou equivalente) gerado a partir de um snapshot deste repositório sem `AUTHORS.md`, `CITATION.cff` e o PDF com nomes; este repositório permanece privado até a decisão. Nenhum nome, e-mail ou domínio dos autores pode aparecer em caminho, comentário ou string do código que vai no snapshot; um teste pode varrer isso antes do release.

**Checklist de reprodutibilidade.** Os itens que o checklist do paper pergunta e este repositório já responde: seeds e n fixados (`analysis.py`, `DEFAULT_SEED=20260915`), barras de erro por bootstrap pareado, versão do writer no `manifest.json` do corpus, flags no relatório de cada braço do produto, licença de cada asset (`eval/anchors/README.md`), aprovação ética e consentimento (`docs/protocolo-etico.md`). O que ainda não responde: o hash do banco de fatos e o commit do sistema de referência, que nenhum comando gravava ainda (conferido no código em 2026-09-25), compute usado por experimento (registrar no relatório quando houver treino), e a licença final.

**Texto.** O texto usa `neurips_2026.sty`, e a fonte dele fica em `paper/`.
