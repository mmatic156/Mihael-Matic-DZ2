"""Fiksirana snimka, putanje i ručno utvrđene odluke o čišćenju."""

from datetime import date
from pathlib import Path

PEPS_URL = "https://github.com/python/peps.git"
PEPS_COMMIT = "e003f7d714e00bf9432f4caffe9b7f8e3a69282d"

ROOT = Path(__file__).resolve().parent.parent
CLONE = ROOT / "data" / "peps"
RESULTS = ROOT / "results"
DOCUMENTS = (ROOT / "README.md", ROOT / "docs" / "report.md")

# Razdoblja prema tome tko ima konačnu ovlast; izvori datuma navedeni su u docs/report.md.
ERAS = (
    ("BDFL", date.min),
    ("BDFL + delegati", date(2012, 5, 5)),
    ("Međurazdoblje", date(2018, 7, 12)),
    ("Steering Council", date(2019, 2, 4)),
)
SPONSOR_RULE = date(2019, 3, 4)

# Ista osoba zapisana na više načina (provjereno u zaglavljima).
PERSON_ALIASES = {
    "Marc-Andre Lemburg": "Marc-André Lemburg",
    "Seth Michael Larson": "Seth Larson",
    "Mariatta Wijaya": "Mariatta",
    "INADA Naoki": "Inada Naoki",
}
# Vrijednosti polja s osobama koje nisu pojedinci.
NOT_A_PERSON = {"The Python core team and community", "C API Working Group"}
