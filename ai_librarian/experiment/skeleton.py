"""Skeleton-conditioned generation, step one: the skeleton.

The proposal (Dados): for each document the section tree and the list of facts each section holds
are fixed A PRIORI, and a language model writes prose from them. That gives two controls a real
corpus cannot: questions derive from declared facts, and citation checking knows which fact SHOULD
have been retrieved. The ideal segmentation is known by construction (S1's exact label).

Everything here is deterministic in the seed. Density, length and structure are the proposal's
three controlled variables and are arguments, never sampled from an undeclared prior.
"""

from __future__ import annotations

import hashlib
import json
import random
from dataclasses import dataclass, asdict

# A small bank so the pipeline has real facts to write from without a model call. The corpus proper
# extends it (JSON with the same shape, see `load_topic_bank`); the LLM writer turns each fact into
# prose. Every fact is a self-contained proposition in one language, and the same topic key exists
# in both languages so a pt/en pair of documents shares its skeleton. "title" gives each language its
# own section title: the title is the first line of every page and enters the chunk, BM25 and the
# embedding, so a pt page under an English heading carries a term no Portuguese question brings.
# It lives inside the bank so `bank_sha256` changes when a title does.
TOPIC_BANK: dict[str, dict] = {
    "cauchy_sequences": {
        "title": {"pt": "Sequências de Cauchy", "en": "Cauchy sequences"},
        "pt": [
            "Uma sequência é de Cauchy quando, para todo epsilon positivo, existe um índice a partir do qual dois termos quaisquer distam menos que epsilon.",
            "Toda sequência convergente em R é de Cauchy.",
            "Em R, toda sequência de Cauchy converge; isso equivale à completude de R.",
            "Nos racionais existem sequências de Cauchy que não convergem em Q, como as aproximações decimais de raiz de 2.",
        ],
        "en": [
            "A sequence is Cauchy when, for every positive epsilon, there is an index beyond which any two terms are less than epsilon apart.",
            "Every convergent sequence in R is Cauchy.",
            "In R every Cauchy sequence converges; this is equivalent to the completeness of R.",
            "In the rationals there are Cauchy sequences that do not converge in Q, such as the decimal approximations of the square root of 2.",
        ],
    },
    "supremum": {
        "title": {"pt": "Supremo", "en": "Supremum"},
        "pt": [
            "Uma cota superior de um conjunto A é um número maior ou igual a todo elemento de A.",
            "O supremo de A é a menor das cotas superiores de A.",
            "O axioma da completude afirma que todo conjunto não vazio e limitado superiormente possui supremo em R.",
            "O supremo de um conjunto não precisa pertencer ao conjunto; o intervalo aberto (0, 1) tem supremo 1.",
        ],
        "en": [
            "An upper bound of a set A is a number greater than or equal to every element of A.",
            "The supremum of A is the least of the upper bounds of A.",
            "The completeness axiom states that every non-empty set bounded above has a supremum in R.",
            "The supremum of a set need not belong to the set; the open interval (0, 1) has supremum 1.",
        ],
    },
    "expectation": {
        "title": {"pt": "Esperança", "en": "Expectation"},
        "pt": [
            "A esperança de uma variável aleatória discreta é a soma dos valores ponderados por suas probabilidades.",
            "A esperança é linear: E[aX + bY] = aE[X] + bE[Y] para quaisquer constantes a e b.",
            "A variância é a esperança do quadrado do desvio em relação à média.",
            "Variáveis independentes têm covariância zero, mas covariância zero não implica independência.",
        ],
        "en": [
            "The expectation of a discrete random variable is the sum of its values weighted by their probabilities.",
            "Expectation is linear: E[aX + bY] = aE[X] + bE[Y] for any constants a and b.",
            "The variance is the expectation of the squared deviation from the mean.",
            "Independent variables have zero covariance, but zero covariance does not imply independence.",
        ],
    },
    "estimators": {
        "title": {"pt": "Estimadores", "en": "Estimators"},
        "pt": [
            "Um estimador é não viesado quando sua esperança é igual ao parâmetro estimado.",
            "A média amostral é um estimador não viesado da média populacional.",
            "A variância amostral com denominador n menos 1 é não viesada; com denominador n, é viesada para baixo.",
            "Consistência significa que o estimador converge em probabilidade para o parâmetro quando n cresce.",
        ],
        "en": [
            "An estimator is unbiased when its expectation equals the parameter being estimated.",
            "The sample mean is an unbiased estimator of the population mean.",
            "The sample variance with denominator n minus 1 is unbiased; with denominator n it is biased downward.",
            "Consistency means the estimator converges in probability to the parameter as n grows.",
        ],
    },
    "limiting_reagent": {
        "title": {"pt": "Reagente limitante", "en": "Limiting reagent"},
        "pt": [
            "O reagente limitante é o que se esgota primeiro e determina a quantidade máxima de produto.",
            "O reagente em excesso sobra ao final da reação, o que explica material remanescente no recipiente.",
            "Para identificar o limitante, dividem-se os mols de cada reagente pelo respectivo coeficiente estequiométrico.",
            "O rendimento teórico é calculado a partir do reagente limitante, nunca do reagente em excesso.",
        ],
        "en": [
            "The limiting reagent is the one consumed first and it sets the maximum amount of product.",
            "The excess reagent remains at the end of the reaction, which explains leftover material in the vessel.",
            "To identify the limiting reagent, divide the moles of each reagent by its stoichiometric coefficient.",
            "The theoretical yield is computed from the limiting reagent, never from the reagent in excess.",
        ],
    },
    "gas_laws": {
        "title": {"pt": "Leis dos gases", "en": "Gas laws"},
        "pt": [
            "A lei dos gases ideais relaciona pressão, volume, quantidade de matéria e temperatura por PV = nRT.",
            "A pressão parcial de um gás numa mistura é a pressão que ele exerceria sozinho no mesmo volume e temperatura.",
            "A temperatura na equação dos gases ideais é sempre absoluta, em kelvin.",
            "Gases reais desviam do comportamento ideal em alta pressão e baixa temperatura.",
        ],
        "en": [
            "The ideal gas law relates pressure, volume, amount of substance and temperature through PV = nRT.",
            "The partial pressure of a gas in a mixture is the pressure it would exert alone at the same volume and temperature.",
            "The temperature in the ideal gas equation is always absolute, in kelvin.",
            "Real gases deviate from ideal behaviour at high pressure and low temperature.",
        ],
    },
}

STRUCTURES = ("prose", "derivation", "table", "list")


@dataclass(frozen=True)
class Fact:
    id: str          # "{doc}:{section}:{k}", stable across renders
    topic: str       # TOPIC_BANK key
    text: str        # the declared proposition the prose must convey


@dataclass(frozen=True)
class Section:
    id: str
    topic: str
    title: str
    facts: tuple[Fact, ...]
    structure: str   # one of STRUCTURES: what the prose is asked to contain besides sentences


@dataclass(frozen=True)
class Skeleton:
    doc_id: str
    language: str            # "pt" | "en"
    density: str             # "shallow" (one topic) | "dense" (topics interleaved)
    pages: int               # 2..20 page-equivalents, the length control
    seed: int
    sections: tuple[Section, ...]

    @property
    def topics(self) -> list[str]:
        return sorted({s.topic for s in self.sections})

    def to_json(self) -> str:
        return json.dumps(asdict(self), ensure_ascii=False, indent=1)

    @staticmethod
    def from_json(text: str) -> "Skeleton":
        d = json.loads(text)
        sections = tuple(
            Section(id=s["id"], topic=s["topic"], title=s["title"], structure=s["structure"],
                    facts=tuple(Fact(**f) for f in s["facts"]))
            for s in d["sections"])
        return Skeleton(doc_id=d["doc_id"], language=d["language"], density=d["density"],
                        pages=d["pages"], seed=d["seed"], sections=sections)


def load_topic_bank(path: str) -> dict[str, dict]:
    """A larger bank in the same shape as TOPIC_BANK: {topic: {lang: [fact, ...], "title": {lang: str}}}.
    "title" is optional per topic and per language; a missing one falls back to the topic key."""
    with open(path, encoding="utf-8") as f:
        bank = json.load(f)
    for topic, by_lang in bank.items():
        for lang, facts in by_lang.items():
            if lang == "title":
                if not isinstance(facts, dict) or not all(isinstance(x, str) and x.strip() for x in facts.values()):
                    raise ValueError(f"topic bank: {topic}/title must map a language to a non-empty string")
            elif not isinstance(facts, list) or not all(isinstance(x, str) and x.strip() for x in facts):
                raise ValueError(f"topic bank: {topic}/{lang} must be a list of non-empty strings")
    return bank


def bank_sha256(bank: dict[str, dict]) -> str:
    """The bank's identity for a corpus manifest: the same facts hash the same however the JSON file
    was formatted, and any changed, added or reordered fact changes the hash."""
    return hashlib.sha256(json.dumps(bank, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()


def _title(bank: dict[str, dict], topic: str, language: str) -> str:
    """The bank's title for the language; the capitalised topic key is the declared fallback for a
    JSON bank that names none (the built-in bank titles every topic in both languages)."""
    return bank[topic].get("title", {}).get(language) or topic.replace("_", " ").capitalize()


def generate_skeleton(*, doc_id: str, seed: int, language: str = "pt", density: str = "dense",
                      pages: int = 4, structures: tuple[str, ...] = STRUCTURES,
                      bank: dict[str, dict] | None = None,
                      sections_per_page: int = 1) -> Skeleton:
    """A deterministic skeleton: `pages * sections_per_page` sections.

    density="shallow": every section draws from ONE topic (the proposal's one-topic-per-document
    regime). density="dense": sections rotate through several topics, and consecutive sections never
    share a topic, so every section boundary is also a TOPIC boundary (the oracle label) and the
    interleaving is what makes self-contained retrieval units matter.

    Facts are drawn without replacement per topic and never drawn again, so no document declares
    the same fact in two sections (a repeated fact makes two questions each labelled with one page
    while the other page also answers). Every section keeps at least one fact: a
    section's draw of 1..3 is capped so the topic's later sections still get one each, and a dense
    document never picks a topic whose facts are all promised. A document that needs more sections
    of one topic than the bank has facts for it is refused; pass a larger `bank`.
    """
    if language not in ("pt", "en"):
        raise ValueError("language must be 'pt' or 'en'")
    if density not in ("shallow", "dense"):
        raise ValueError("density must be 'shallow' or 'dense'")
    if not 2 <= pages <= 20:
        raise ValueError("pages must be within the proposal's 2..20 range")
    bank = bank or TOPIC_BANK
    rng = random.Random(seed)
    topics = sorted(bank)
    n_sections = pages * sections_per_page
    capacity = {t: len(bank[t][language]) for t in topics}
    if density == "shallow":
        chosen = [rng.choice(topics)] * n_sections
    else:
        k = min(len(topics), max(2, n_sections))
        pool = rng.sample(topics, k)
        chosen = []
        for _ in range(n_sections):
            candidates = [t for t in pool if (not chosen or t != chosen[-1]) and chosen.count(t) < capacity[t]]
            if not candidates:
                raise ValueError(f"the topic bank has too few facts for {n_sections} dense sections; pass a larger bank")
            chosen.append(rng.choice(candidates))
    for topic in set(chosen):
        if chosen.count(topic) > capacity[topic]:
            raise ValueError(f"{chosen.count(topic)} sections of {topic!r} need more than the bank's "
                             f"{capacity[topic]} {language} facts; pass a larger bank")
    cursors: dict[str, list[str]] = {}
    sections = []
    for i, topic in enumerate(chosen):
        if topic not in cursors:
            cursors[topic] = rng.sample(bank[topic][language], capacity[topic])
        facts_avail = cursors[topic]
        later = chosen[i + 1:].count(topic)
        n_facts = min(len(facts_avail) - later, rng.choice((1, 2, 2, 3)))
        picked = [facts_avail.pop(0) for _ in range(n_facts)]
        sec_id = f"{doc_id}:s{i:02d}"
        sections.append(Section(
            id=sec_id, topic=topic, title=_title(bank, topic, language), structure=rng.choice(structures),
            facts=tuple(Fact(id=f"{sec_id}:f{k}", topic=topic, text=t) for k, t in enumerate(picked)),
        ))
    return Skeleton(doc_id=doc_id, language=language, density=density, pages=pages, seed=seed,
                    sections=tuple(sections))
