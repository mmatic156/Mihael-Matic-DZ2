"""Raščlamba i čišćenje PEP zaglavlja."""

import re
from datetime import date

from pepstudy.config import NOT_A_PERSON, PERSON_ALIASES

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
FIELD = re.compile(r"([A-Za-z][A-Za-z-]*):(.*)")
DAY = re.compile(r"(\d{1,2})-([A-Z][a-z]{2})-(\d{4})")
STATUSES = {
    "Draft", "Active", "Accepted", "Provisional", "Deferred",
    "Rejected", "Withdrawn", "Final", "Superseded",
}  # fmt: skip
# Nazivi iz starijih verzija datoteka i njihov današnji ekvivalent.
OLD_STATUSES = {
    "Incomplete": "Draft", "Approved": "Accepted", "Complete": "Final", "Finished": "Final",
    "Postponed": "Deferred", "Replaced": "Superseded", "Withdrawal": "Withdrawn",
}  # fmt: skip


def parse(text: str) -> dict[str, str]:
    """Čita polja do prvog praznog retka; uvučeni redci nastavljaju prethodno polje."""
    fields: dict[str, str] = {}
    key = ""
    for line in text.lstrip("\ufeff\r\n").splitlines():
        if not line.strip():
            break
        if line[0] in " \t" and key:
            fields[key] = f"{fields[key]} {line.strip()}".strip()
        elif match := FIELD.match(line):
            key = match[1].lower()
            fields[key] = match[2].strip()
    return fields


def parse_day(value: str) -> date | None:
    """Vraća prvi datum oblika dd-mmm-yyyy, neovisno o jeziku sustava."""
    match = DAY.search(value)
    if not match or match[2] not in MONTHS:
        return None
    return date(int(match[3]), MONTHS.index(match[2]) + 1, int(match[1]))


def parse_status(value: str) -> str:
    """Svodi status na službeni naziv; ostale vrijednosti vraća nepromijenjene."""
    first = value.split(maxsplit=1)[0].strip(".,;").capitalize() if value.split() else ""
    first = OLD_STATUSES.get(first, first)
    return first if first in STATUSES else value


def parse_people(value: str) -> list[str]:
    """Izdvaja osobe bez adresa e-pošte, sufiksa i dvostrukih zapisa."""
    value = re.sub(r"<[^>]*>|\([^)]*\)", "", value)
    value = re.sub(r",\s*Jr\.", " Jr.", value)
    names = (" ".join(name.split()) for name in value.split(","))
    people = (PERSON_ALIASES.get(name, name) for name in names if name)
    return [name for name in dict.fromkeys(people) if name not in NOT_A_PERSON]
