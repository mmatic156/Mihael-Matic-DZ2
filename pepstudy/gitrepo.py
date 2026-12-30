"""Čitanje repozitorija python/peps isključivo na fiksiranom commitu."""

import os
import re
import subprocess
from collections.abc import Iterator
from datetime import UTC, date, datetime

from pepstudy.config import CLONE, PEPS_COMMIT, PEPS_URL

PEP_PATH = re.compile(r"(?:peps/)?pep-(\d{4})\.(?:txt|rst)")


def _git(*args: str, stdin: bytes | None = None) -> bytes:
    # Korisnička git konfiguracija ne smije utjecati na ispis, a time ni na brojke.
    env = os.environ | {
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_TERMINAL_PROMPT": "0",
    }
    command = ["git", *args]
    return subprocess.run(command, input=stdin, stdout=subprocess.PIPE, check=True, env=env).stdout


def _repo(*args: str, stdin: bytes | None = None) -> bytes:
    return _git("-C", str(CLONE), *args, stdin=stdin)


def ensure_clone() -> None:
    """Klonira repozitorij ako ga nema i potvrđuje da sadrži fiksirani commit."""
    if not (CLONE / ".git").exists():
        CLONE.parent.mkdir(parents=True, exist_ok=True)
        _git("clone", "--quiet", "--no-checkout", PEPS_URL, str(CLONE))
    _repo("cat-file", "-e", f"{PEPS_COMMIT}^{{commit}}")


def pinned_day() -> date:
    """Dan fiksiranog commita; dob PEP-ova računa se prema njemu, a ne prema današnjem datumu."""
    stamp = int(_repo("show", "-s", "--format=%ct", PEPS_COMMIT))
    return datetime.fromtimestamp(stamp, UTC).date()


def _read_blobs(blobs: list[str]) -> dict[str, str]:
    raw = _repo("cat-file", "--batch", stdin="\n".join(blobs).encode() + b"\n")
    result = {}
    position = 0
    for blob in blobs:
        end = raw.index(b"\n", position)
        size = int(raw[position:end].split()[2])
        # Stare verzije nisu sve u UTF-8; zaglavlja koja čitamo svejedno su čitljiva.
        result[blob] = raw[end + 1 : end + 1 + size].decode("utf-8", errors="replace")
        position = end + 1 + size + 1
    return result


def snapshot() -> dict[int, str]:
    """Vraća tekst svakog PEP-a u fiksiranom commitu."""
    blobs = {}
    for line in _repo("ls-tree", "-r", PEPS_COMMIT).decode().splitlines():
        meta, path = line.split("\t", 1)
        if match := PEP_PATH.fullmatch(path):
            blobs[int(match[1])] = meta.split()[2]
    texts = _read_blobs(sorted(set(blobs.values())))
    return {number: texts[blob] for number, blob in sorted(blobs.items())}


def versions() -> Iterator[tuple[int, date, str]]:
    """Vraća sve verzije PEP datoteka, od najstarije, s datumom commita (UTC)."""
    # Ne koristi se --first-parent: spajanje 79146412 (srpanj 2018.) kao prvog roditelja ima
    # zastarjelu osobnu granu, pa bi mjeseci promjena dobili datum spajanja umjesto stvarnoga.
    log = _repo(
        "log", "--no-merges", "--date-order", "--reverse", "--raw", "--no-abbrev", "--no-renames",
        "--format=commit %ct", PEPS_COMMIT,
    ).decode("utf-8", errors="replace")  # fmt: skip
    entries = []
    day = date.min
    for line in log.splitlines():
        if line.startswith("commit "):
            day = datetime.fromtimestamp(int(line[7:]), UTC).date()
        elif line.startswith(":"):
            meta, path = line.split("\t", 1)
            blob, action = meta.split()[3:5]
            match = PEP_PATH.fullmatch(path)
            if match and action != "D":
                entries.append((int(match[1]), day, blob))
    texts = _read_blobs(sorted({blob for _, _, blob in entries}))
    for number, day, blob in entries:
        yield number, day, texts[blob]


def history_facts() -> dict[str, int]:
    """Broji osobitosti povijesti koje utječu na tumačenje datuma."""
    stamps = _repo("log", "--format=%at %ct %P", PEPS_COMMIT).decode().splitlines()
    rows = [line.split() for line in stamps]
    return {
        "commits": len(rows),
        "commits_merge": sum(len(row) > 3 for row in rows),
        "commits_date_differs_week": sum(abs(int(r[1]) - int(r[0])) > 7 * 86400 for r in rows),
    }
