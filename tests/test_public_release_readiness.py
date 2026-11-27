"""What a public research repository has to keep true, checked on every run: no machine paths, no
credentials, no human data, every dataset with its licence and source, the files a reader expects,
and a paper whose citations all resolve."""

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

_SKIP_DIRS = {".git", ".venv", "__pycache__", ".pytest_cache", "runs", "node_modules",
              ".ai_librarian_work"}


def _tracked_files(suffixes: tuple[str, ...] | None = None):
    for path in ROOT.rglob("*"):
        if not path.is_file() or set(path.parts) & _SKIP_DIRS:
            continue
        if suffixes and path.suffix not in suffixes:
            continue
        yield path


def _text_files():
    return _tracked_files((".py", ".md", ".toml", ".yml", ".yaml", ".cff", ".jsonl", ".tex", ".bib"))


def test_the_scan_actually_visits_the_repository():
    """O piso. Um scanner que não encontra arquivo nenhum passa em tudo abaixo, e nada num teste
    verde diria que ele varreu um diretório vazio."""
    found = list(_text_files())
    assert len(found) >= 25, f"a varredura encontrou só {len(found)} arquivos; ela está cega"
    assert any(p.name == "README.md" for p in found)
    assert any(p.suffix == ".py" and "ai_librarian" in p.parts for p in found)


def test_no_local_machine_path_survives():
    """Um caminho absoluto de máquina diz o nome de quem escreveu e não funciona para mais
    ninguém. É a coisa que mais aparece num repositório de pesquisa que nasceu no laptop de
    alguém."""
    local = re.compile(r"(/Users/[a-z]|/home/[a-z]|[A-Z]:\\\\Users\\\\)", re.I)
    offenders = []
    for path in _text_files():
        if path.name == "test_public_release_readiness.py":
            continue   # o padrão está escrito aqui
        for n, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if local.search(line):
                offenders.append(f"{path.relative_to(ROOT)}:{n}")
    assert not offenders, f"caminhos locais: {offenders}"


def test_no_credential_shaped_string_survives():
    key_like = re.compile(
        r"(sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{30,}|"
        r"api[_-]?key\s*=\s*['\"][A-Za-z0-9]{16,}|-----BEGIN [A-Z ]*PRIVATE KEY-----)", re.I)
    offenders = [str(p.relative_to(ROOT)) for p in _text_files()
                 if p.name != "test_public_release_readiness.py"
                 and key_like.search(p.read_text(encoding="utf-8", errors="replace"))]
    assert not offenders, f"parecem carregar credencial: {offenders}"


def _git_tracked(subdir: str) -> list[str] | None:
    """What git tracks under `subdir`, or None when this is not a git checkout (a source tarball)."""
    try:
        out = subprocess.run(["git", "ls-files", "--", subdir], cwd=ROOT, capture_output=True, text=True, check=True)
    except (OSError, subprocess.CalledProcessError):
        return None
    return out.stdout.splitlines()


def test_no_anchor_data_is_committed():
    """As âncoras são de terceiros, cada uma com a sua licença, e `.gitignore` as mantém fora.
    Um arquivo de dataset commitado é uma redistribuição que ninguém decidiu fazer.

    O teste pergunta ao git o que está commitado, e não ao disco: quem baixa as âncoras como o README
    manda (`eval/anchors/<nome>/`, ignorado pelo `.gitignore`) não pode, por isso, ver a suíte falhar.
    Fora de um checkout git, sem como perguntar, cai para o disco."""
    allowed = {"README.md", ".gitkeep"}
    tracked = _git_tracked("eval/anchors")
    if tracked is None:
        anchors = ROOT / "eval" / "anchors"
        tracked = [str(p.relative_to(ROOT)) for p in anchors.rglob("*") if p.is_file()]
    stray = [t for t in tracked if Path(t).name not in allowed]
    assert not stray, f"dado de âncora na árvore: {stray}"


def test_every_registered_dataset_carries_licence_source_and_citation():
    """A pergunta de licenciamento é decidível só se o registro responder por cada dataset. Vale
    tanto para publicar este repositório quanto para publicar qualquer derivado."""
    from ai_librarian.eval.anchors import ANCHORS
    assert len(ANCHORS) >= 5
    for name, anchor in ANCHORS.items():
        assert anchor.licence_note.strip(), f"{name} sem nota de licença"
        assert anchor.homepage.startswith("https://"), f"{name} sem fonte"
        assert anchor.citation.strip(), f"{name} sem citação"


def test_the_files_a_public_research_repository_is_expected_to_have_exist():
    for name in ("LICENSE", "README.md", "CITATION.cff", "CONTRIBUTING.md",
                 "CODE_OF_CONDUCT.md", "SECURITY.md", "AUTHORS.md"):
        assert (ROOT / name).exists(), f"falta {name}"


def test_the_licence_still_says_it_is_not_open_yet_or_says_which_licence_it_is():
    """O item que mais custa errar. Publicar sem trocar o LICENSE publica o código sob "todos os
    direitos reservados": visível e inutilizável. Este teste não força a troca — força que o
    arquivo diga uma das duas coisas, e não fique ambíguo."""
    text = (ROOT / "LICENSE").read_text(encoding="utf-8").lower()
    reserved = "todos os direitos reservados" in text or "all rights reserved" in text
    named = "apache" in text or "creative commons" in text or "cc by" in text or "mit license" in text
    assert reserved or named, "o LICENSE não diz nem que é fechado nem qual licença aberta é"


def test_the_paper_source_is_mirrored_not_only_the_pdf():
    """O snapshot anonimizado da submissão (decisão 0004) precisa do fonte, e um PDF sozinho não
    reconstrói uma submissão."""
    paper = ROOT / "paper"
    assert (paper / "relatorio.tex").exists()
    assert (paper / "references.bib").exists()


def test_every_citation_key_used_by_the_paper_is_defined_in_the_bibliography():
    """Uma citação sem entrada vira `[?]` no PDF, e ninguém lê o log do LaTeX. Pegou três chaves
    que os slides citavam e o .bib não tinha (koshorek, hinton, choi)."""
    paper = ROOT / "paper"
    bib = (paper / "references.bib").read_text(encoding="utf-8")
    defined = set(re.findall(r"@\w+\{([^,]+),", bib))
    used: set[str] = set()
    for tex in paper.glob("*.tex"):
        for group in re.findall(r"\\cite[a-z]*\*?(?:\[[^\]]*\])*\{([^}]+)\}",
                                tex.read_text(encoding="utf-8")):
            used |= {k.strip() for k in group.split(",") if k.strip()}
    assert used, "nenhuma citação encontrada; o extrator quebrou"
    assert used <= defined, f"citadas e não definidas: {sorted(used - defined)}"
