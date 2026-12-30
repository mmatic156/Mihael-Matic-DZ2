"""Zapis rezultata i usporedba brojki u dokumentima s ispisom koda."""

import csv
import json
import re
from pathlib import Path

from pepstudy.config import DOCUMENTS, PEPS_COMMIT, RESULTS, ROOT
from pepstudy.metrics import Results
from pepstudy.proposals import Proposal

# Brojka u tekstu nosi nevidljivu oznaku: 749<!--=svi-->
VALUE = re.compile(r"(?P<text>[−–-]?\d[\d,]*(?: %)?|–)<!--=(?P<key>[^>]+?)-->")
MARKER = re.compile(r"<!--=(?P<key>[^>]+?)-->")
TABLE = re.compile(r"<!--tablica (?P<key>[\w-]+)-->\n.*?<!--/tablica-->", re.DOTALL)


def markdown(results: Results, key: str) -> str:
    """Pretvara tablicu u Markdown."""
    head, rows = results.tables[key]
    lines = [head, ["---"] * len(head), *rows]
    return "\n".join("| " + " | ".join(line) + " |" for line in lines)


def write(results: Results, proposals: list[Proposal]) -> None:
    """Zapisuje sve brojke, tablice i očišćene podatke u results/."""
    RESULTS.mkdir(exist_ok=True)
    tables = "\n\n".join(f"## {key}\n\n{markdown(results, key)}" for key in results.tables)
    values = "\n".join(f"- `{key}`: {value}" for key, value in results.values.items())
    text = f"# Rezultati za {PEPS_COMMIT}\n\n{tables}\n\n## Pojedinačne brojke\n\n{values}\n"
    (RESULTS / "results.md").write_text(text, encoding="utf-8", newline="\n")
    (RESULTS / "values.json").write_text(
        json.dumps(results.values, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    with (RESULTS / "peps.csv").open("w", encoding="utf-8", newline="") as file:
        table = csv.writer(file, lineterminator="\n")
        table.writerow(["pep", "type", "topic", "status", "outcome", "created", "decision", "days", "authors"])
        for p in proposals:
            table.writerow(
                [p.number, p.kind, "; ".join(p.topics), p.status, p.outcome, p.created,
                 p.decision_day or "", "" if p.days is None else p.days, len(p.authors)]
            )  # fmt: skip


def fill(text: str, results: Results) -> str:
    """Vraća tekst u kojemu su sve označene brojke i tablice zamijenjene ispisom koda."""
    if len(VALUE.findall(text)) != len(MARKER.findall(text)):
        raise ValueError("Oznaka brojke ne stoji neposredno iza broja.")
    text = VALUE.sub(lambda m: f"{results.values[m['key']]}<!--={m['key']}-->", text)
    return TABLE.sub(
        lambda m: f"<!--tablica {m['key']}-->\n\n{markdown(results, m['key'])}\n\n<!--/tablica-->",
        text,
    )


def outdated(results: Results, *, update: bool) -> list[Path]:
    """Pronalazi dokumente čije se brojke razlikuju od ispisa i po želji ih osvježava."""
    changed = []
    for path in DOCUMENTS:
        old = path.read_text(encoding="utf-8")
        new = fill(old, results)
        if PEPS_COMMIT not in old:
            raise ValueError(f"{path.name} ne navodi fiksirani commit.")
        if new != old:
            changed.append(path.relative_to(ROOT))
            if update:
                path.write_text(new, encoding="utf-8", newline="\n")
    return changed
