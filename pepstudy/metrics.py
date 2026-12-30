"""Mjerenja nad PEP-ovima: svaka funkcija dodaje imenovane brojke i tablice."""

from collections import Counter
from collections.abc import Iterable, Sequence
from datetime import date, timedelta
from itertools import pairwise
from statistics import median, quantiles

from pepstudy.config import ERAS, SPONSOR_RULE
from pepstudy.proposals import ACCEPTED, DECIDED, DEFERRED, DRAFT, REJECTED, WITHDRAWN, Proposal

STANDARDS = "Standards Track"
STATUS_ORDER = (
    "Final", "Accepted", "Provisional", "Active", "Superseded",
    "Rejected", "Withdrawn", "Deferred", "Draft", "April Fool!",
)  # fmt: skip
KINDS = (STANDARDS, "Informational", "Process")
# Ishod se uspoređuje na jednakom roku od dvije godine jer noviji PEP-ovi inače
# izgledaju sporije i neodlučenije samo zato što su mlađi.
WINDOW = timedelta(days=730)


class Results:
    """Skup imenovanih brojki i tablica koje izvještaj smije navoditi."""

    def __init__(self) -> None:
        """Stvara prazan skup rezultata."""
        self.values: dict[str, str] = {}
        self.tables: dict[str, tuple[Sequence[str], list[list[str]]]] = {}

    def number(self, key: str, value: float, digits: int = 0) -> None:
        """Bilježi broj s decimalnim zarezom."""
        self.values[key] = decimal(value, digits)

    def share(self, key: str, part: int, whole: int) -> None:
        """Bilježi udio u postocima na jednu decimalu."""
        self.values[key] = percent(part, whole)

    def table(self, key: str, head: Sequence[str], rows: Iterable[Sequence[object]]) -> None:
        """Bilježi tablicu."""
        self.tables[key] = (head, [[str(cell) for cell in row] for row in rows])


def decimal(value: float, digits: int = 0) -> str:
    """Oblikuje broj po hrvatskom pravopisu."""
    return f"{value:.{digits}f}".replace(".", ",")


def percent(part: int, whole: int) -> str:
    """Oblikuje udio kao postotak ili crticu ako nema nazivnika."""
    return f"{decimal(100 * part / whole, 1)} %" if whole else "–"


def era_of(day: date) -> str:
    """Razdoblje upravljanja kojemu dan pripada."""
    return next(name for name, start in reversed(ERAS) if day >= start)


def spread(days: list[int]) -> tuple[str, str, str]:
    """Donji kvartil, medijan i gornji kvartil u danima."""
    if len(days) < 2:
        return "–", "–", "–"
    low, _, high = quantiles(days, n=4, method="inclusive")
    return decimal(low), decimal(median(days)), decimal(high)


def outcomes(everything: list[Proposal], out: Results) -> None:
    """Koliko PEP-ova ima koji status i koliko je često odgovor niječan."""
    by_kind = Counter((p.status, p.kind) for p in everything)
    out.table(
        "statusi",
        ("Status", *KINDS, "Ukupno"),
        [
            [status, *(by_kind[status, kind] for kind in KINDS),
             sum(by_kind[status, kind] for kind in KINDS)]
            for status in STATUS_ORDER
        ]
        + [["**Ukupno**", *(sum(p.kind == k for p in everything) for k in KINDS), len(everything)]],
    )  # fmt: skip
    groups = (*DECIDED, DEFERRED, DRAFT, "zamijenjen bez odluke", "izvan skupa")
    counts = Counter((p.outcome, p.kind == STANDARDS) for p in everything)
    standards = [p for p in everything if p.kind == STANDARDS]
    out.table(
        "ishodi",
        ("Ishod", "Svi PEP-ovi", "Udio", "Standards Track", "Udio"),
        [
            [
                group,
                (total := counts[group, True] + counts[group, False]),
                percent(total, len(everything)),
                counts[group, True],
                percent(counts[group, True], len(standards)),
            ]
            for group in groups
        ],
    )
    out.number("svi", len(everything))
    out.number("st", len(standards))
    for status in STATUS_ORDER:
        out.number(f"status.{status}", sum(p.status == status for p in everything))
    decided = [p for p in standards if p.decided]
    out.number("st.odluceni", len(decided))
    for name, group in (("prihvaceni", ACCEPTED), ("odbijeni", REJECTED), ("povuceni", WITHDRAWN)):
        amount = sum(p.outcome == group for p in decided)
        out.number(f"st.{name}", amount)
        out.share(f"st.{name}.udio", amount, len(decided))
    negative = sum(p.outcome in (REJECTED, WITHDRAWN) for p in decided)
    out.number("st.nijecni", negative)
    out.share("st.nijecni.udio", negative, len(decided))


def timing(everything: list[Proposal], out: Results) -> None:
    """Vrijeme od nastanka do odluke, po ishodu, razdoblju i temi."""
    standards = [p for p in everything if p.kind == STANDARDS]
    rows = []
    for group in DECIDED:
        chosen = [p for p in standards if p.outcome == group]
        days = [p.days for p in chosen if p.days is not None]
        low, middle, high = spread(days)
        rows.append(
            [
                group,
                len(chosen),
                len(days),
                low,
                middle,
                high,
                percent(sum(d <= 365 for d in days), len(days)),
            ]
        )
        key = {ACCEPTED: "prihvaceni", REJECTED: "odbijeni", WITHDRAWN: "povuceni"}[group]
        out.values[f"vrijeme.{key}"] = middle
    out.table(
        "vrijeme",
        ("Ishod", "Odlučeno", "Izmjereno", "Q1", "Medijan", "Q3", "Unutar 365 dana"),
        rows,
    )
    rows = []
    for era, _ in ERAS:
        cells: list[object] = [era]
        for group in DECIDED:
            days = [p.days for p in standards if p.outcome == group and p.days is not None and era_of(p.created) == era]
            cells += [len(days), spread(days)[1]]
        rows.append(cells)
        key = _era_key(era)
        out.values[f"vrijeme.prihvaceni.{key}"] = str(cells[2])
    out.table(
        "vrijeme-razdoblja",
        (
            "Razdoblje nastanka",
            "Prihvaćeni n",
            "medijan",
            "Odbijeni n",
            "medijan",
            "Povučeni n",
            "medijan",
        ),
        rows,
    )


def _era_key(era: str) -> str:
    return {
        "BDFL": "bdfl",
        "BDFL + delegati": "delegati",
        "Međurazdoblje": "medu",
        "Steering Council": "sc",
    }[era]


def windowed(everything: list[Proposal], pinned: date, out: Results) -> None:
    """Stanje dvije godine nakon nastanka, usporedivo među razdobljima i temama."""
    mature = [p for p in everything if p.kind == STANDARDS and p.created + WINDOW <= pinned]
    out.number("rok.uzorak", len(mature))
    out.number("rok.premladi", sum(p.kind == STANDARDS for p in everything) - len(mature))

    def row(label: str, chosen: list[Proposal], key: str = "") -> list[object]:
        in_time = Counter(p.outcome for p in chosen if p.decision_day and p.decision_day <= p.created + WINDOW)
        shares = [percent(in_time[group], len(chosen)) for group in DECIDED]
        open_share = percent(len(chosen) - sum(in_time.values()), len(chosen))
        # Samo prihvaćeni unutar roka: medijan tada ne ovisi o tome koliko je razdoblje dugo.
        quick = [
            p.days for p in chosen
            if p.outcome == ACCEPTED and p.days is not None and p.days <= WINDOW.days
        ]  # fmt: skip
        middle = spread(quick)[1]
        if key:
            for name, value in zip(("prihvaceni", "odbijeni", "povuceni"), shares, strict=True):
                out.values[f"rok.{key}.{name}"] = value
            out.values[f"rok.{key}.otvoreni"] = open_share
            out.values[f"rok.{key}.medijan"] = middle
            out.number(f"rok.{key}.n", len(chosen))
        return [label, len(chosen), *shares, open_share, middle]

    head = ("PEP-ova", "Prihvaćeno", "Odbijeno", "Povučeno", "Bez odluke", "Medijan prihvaćenih")
    out.table(
        "rok-razdoblja",
        ("Razdoblje nastanka", *head),
        [row(e, [p for p in mature if era_of(p.created) == e], _era_key(e)) for e, _ in ERAS],
    )
    # Trogodišnji odsječci pokazuju je li pomak nagao ili nastavak ranijeg kretanja.
    out.table(
        "rok-odsjecci",
        ("Godine nastanka", *head),
        [
            row(f"{y}.–{y + 2}.", [p for p in mature if y <= p.created.year <= y + 2])
            for y in range(2000, pinned.year - 1, 3)
        ],
    )
    current = [p for p in mature if era_of(p.created) == "Steering Council"]
    out.table(
        "rok-teme",
        ("Tema (Steering Council)", *head),
        [
            row("Packaging", [p for p in current if "Packaging" in p.topics], "paketi"),
            row("Typing", [p for p in current if "Typing" in p.topics], "tipovi"),
            row("bez teme", [p for p in current if not p.topics], "jezik"),
        ],
    )


def participation(everything: list[Proposal], pinned: date, out: Results) -> None:
    """Broj autora, koncentracija autorstva i pritok novih autora."""
    written = Counter(name for p in everything for name in p.authors)
    ranked = [name for name, _ in written.most_common()]
    slots = written.total()
    out.number("autori", len(written))
    out.number("autorstva", slots)
    once = sum(count == 1 for count in written.values())
    out.number("autori.jednom", once)
    out.share("autori.jednom.udio", once, len(written))
    rows = []
    for size in (1, 5, 10, 20, 50):
        top = set(ranked[:size])
        covered = sum(bool(top & set(p.authors)) for p in everything)
        in_slots = sum(written[name] for name in top)
        rows.append([size, in_slots, percent(in_slots, slots), covered, percent(covered, len(everything))])
        out.share(f"top{size}.autorstva", in_slots, slots)
        out.share(f"top{size}.pepovi", covered, len(everything))
    out.table(
        "koncentracija",
        (
            "Najaktivnijih autora",
            "Autorstava",
            "Udio autorstava",
            "PEP-ova s barem jednim",
            "Udio PEP-ova",
        ),
        rows,
    )

    ordered = sorted(everything, key=lambda p: (p.created, p.number))
    debut: dict[str, Proposal] = {}
    for p in ordered:
        for name in p.authors:
            debut.setdefault(name, p)
    # Prvijenac: nijedan autor nema PEP nastao ranije.
    only_new = {
        p.number for p in everything if p.authors and all(debut[name].created >= p.created for name in p.authors)
    }
    rows = []
    for year in range(2000, pinned.year + 1):
        created = [p for p in everything if p.created.year == year]
        active = {name for p in created for name in p.authors}
        fresh = {name for name in active if debut[name].created.year == year}
        decided = Counter(p.outcome for p in everything if p.decision_day and p.decision_day.year == year)
        rows.append(
            [year, len(created), len(active), len(fresh), percent(len(fresh), len(active)),
             *(decided[group] for group in DECIDED)]
        )  # fmt: skip
    out.table(
        "godine",
        (
            "Godina",
            "Novi PEP-ovi",
            "Autori",
            "Novi autori",
            "Udio novih",
            "Prihvaćeno",
            "Odbijeno",
            "Povučeno",
        ),
        rows,
    )

    ends = [start for _, start in ERAS[1:]] + [pinned + timedelta(days=1)]
    rows = []
    for (era, start), end in zip(ERAS, ends, strict=True):
        begin = max(start, min(p.created for p in everything))
        years = (end - begin).days / 365.25
        created = [p for p in everything if era_of(p.created) == era]
        fresh = sum(era_of(p.created) == era for p in debut.values())
        first = sum(p.number in only_new for p in created)
        size = sum(len(p.authors) for p in created) / len(created)
        rows.append(
            [era, len(created), decimal(len(created) / years, 1), fresh, decimal(fresh / years, 1),
             percent(first, len(created)), decimal(size, 2)]
        )  # fmt: skip
        key = _era_key(era)
        out.number(f"tempo.{key}", len(created) / years, 1)
        out.number(f"novi.{key}", fresh / years, 1)
        out.share(f"prvijenci.{key}", first, len(created))
        out.number(f"autora_po_pepu.{key}", size, 2)
    out.table(
        "sudjelovanje-razdoblja",
        ("Razdoblje", "PEP-ova", "PEP-ova godišnje", "Novih autora", "Novih autora godišnje",
         "PEP-ovi samo novih autora", "Autora po PEP-u"),
        rows,
    )  # fmt: skip

    # Tko prolazi: Standards Track prvijenci nasuprot PEP-ovima s barem jednim iskusnim autorom.
    rows = []
    for era, _ in ERAS:
        for label, wanted, key in (
            ("samo novi autori", True, "novi"),
            ("barem jedan iskusan", False, "iskusni"),
        ):
            chosen = [
                p for p in everything
                if p.kind == STANDARDS and p.decided and era_of(p.created) == era
                and (p.number in only_new) == wanted
            ]  # fmt: skip
            good = sum(p.outcome == ACCEPTED for p in chosen)
            rows.append([era, label, len(chosen), good, percent(good, len(chosen))])
            out.share(f"uspjeh.{_era_key(era)}.{key}", good, len(chosen))
    out.table("uspjeh-novih", ("Razdoblje", "Autori", "Odlučeno", "Prihvaćeno", "Udio"), rows)


def deciders(everything: list[Proposal], out: Results) -> None:
    """Zabilježeni delegati i sponzori te njihova koncentracija."""
    standards = [p for p in everything if p.kind == STANDARDS and p.decided]
    rows = []
    for topic in ("Packaging", "Typing", "bez teme"):
        for era, _ in ERAS:
            chosen = [
                p for p in standards
                if p.decision_day and era_of(p.decision_day) == era
                and (topic in p.topics or (topic == "bez teme" and not p.topics))
            ]  # fmt: skip
            named = sum(bool(p.delegates) for p in chosen)
            rows.append([topic, era, len(chosen), named, percent(named, len(chosen))])
            out.share(f"delegat.{topic.split()[0]}.{_era_key(era)}", named, len(chosen))
    out.table("delegati", ("Tema", "Razdoblje odluke", "Odlučeno", "S delegatom", "Udio"), rows)

    rows = []
    for label, key, field in (
        ("Delegati", "delegati", "delegates"),
        ("Sponzori", "sponzori", "sponsors"),
    ):
        for topic in ("svi", "Packaging"):
            chosen = [p for p in everything if topic in ("svi", *p.topics)]
            people = Counter(name for p in chosen for name in getattr(p, field))
            top3 = sum(count for _, count in people.most_common(3))
            with_field = sum(bool(getattr(p, field)) for p in chosen)
            rows.append([label, topic, with_field, len(people), top3, percent(top3, people.total())])
            suffix = "" if topic == "svi" else ".paketi"
            out.number(f"{key}{suffix}.pepovi", with_field)
            out.number(f"{key}{suffix}.osobe", len(people))
            out.share(f"{key}{suffix}.top3", top3, people.total())
    out.table(
        "koncentracija-uloga",
        (
            "Uloga",
            "Tema",
            "PEP-ova s poljem",
            "Različitih osoba",
            "Imenovanja prve trojke",
            "Udio prve trojke",
        ),
        rows,
    )
    out.number("delegat.autor", sum(bool(set(p.delegates) & set(p.authors)) for p in everything))

    after = [p for p in everything if p.created >= SPONSOR_RULE]
    out.number("sponzor.nakon", len(after))
    out.number("sponzor.nakon.s", sum(bool(p.sponsors) for p in after))
    out.share("sponzor.nakon.udio", sum(bool(p.sponsors) for p in after), len(after))
    out.number("sponzor.prije.s", sum(bool(p.sponsors) for p in everything if p.created < SPONSOR_RULE))
    rows = []
    for label, wanted, key in (("sa sponzorom", True, "s"), ("bez sponzora", False, "bez")):
        chosen = [p for p in after if p.kind == STANDARDS and bool(p.sponsors) == wanted]
        tally = Counter(p.outcome for p in chosen)
        decided = sum(tally[group] for group in DECIDED)
        rows.append(
            [
                label,
                len(chosen),
                decided,
                *(tally[g] for g in DECIDED),
                percent(tally[ACCEPTED], decided),
            ]
        )
        out.share(f"sponzor.uspjeh.{key}", tally[ACCEPTED], decided)
    out.table(
        "sponzori",
        (
            "Standards Track od 4. 3. 2019.",
            "PEP-ova",
            "Odlučeno",
            "Prihvaćeno",
            "Odbijeno",
            "Povučeno",
            "Udio prihvaćenih",
        ),
        rows,
    )


def quality(everything: list[Proposal], notes: Counter[str], history: dict[str, int], out: Results) -> None:
    """Koliko zapisa mijenja svaka odluka o čišćenju i koliko su datumi pouzdani."""
    decided = [p for p in everything if p.decided]
    standards = [p for p in decided if p.kind == STANDARDS]
    late = [(p.timeline[0][0] - p.created).days for p in everything]
    facts = {
        "verzije": notes["versions"],
        "verzije.stari_status": notes["versions_renamed"],
        "verzije.bez_statusa": notes["versions_skipped"],
        "alias": notes["alias"],
        "sufiks": notes["suffix"],
        "nije_osoba": notes["not_a_person"],
        "prazan_delegat": notes["empty_delegate"],
        "commiti": history["commits"],
        "commiti.spajanja": history["commits_merge"],
        "commiti.razlika_datuma": history["commits_date_differs_week"],
        "odluceni": len(decided),
        "odluka.resolution": sum(p.resolution_usable for p in decided),
        "odluka.git": sum(not p.resolution_usable for p in decided),
        "resolution.polje": sum(p.has_resolution for p in everything),
        "resolution.datum": sum(p.resolution_day is not None for p in everything),
        "resolution.tipfeler": sum(p.resolution_day is not None and not p.resolution_usable for p in everything),
        "bez_trajanja": sum(p.days is None for p in decided),
        "bez_trajanja.st": sum(p.days is None for p in standards),
        "st.izmjereno": sum(p.days is not None for p in standards),
        "bez_trajanja.negativno": sum(
            p.days is None and not (p.born_decided and not p.resolution_usable) for p in decided
        ),
        "kasni_ulazak": sum(days > 365 for days in late),
        "rani_ulazak": sum(days < 0 for days in late),
        "active.nacrt": sum(
            any(s == "Active" and g == DRAFT for (_, s), g in zip(p.timeline, p.groups, strict=True))
            for p in everything
        ),
        "superseded.odbijen": sum(p.status == "Superseded" and p.outcome == REJECTED for p in everything),
        "superseded.povucen": sum(p.status == "Superseded" and p.outcome == WITHDRAWN for p in everything),
        "superseded.bez_odluke": sum(p.outcome == "zamijenjen bez odluke" for p in everything),
        "promjena_odluke": sum(
            any(a != b and a in DECIDED and b in DECIDED for a, b in pairwise(p.groups)) for p in everything
        ),
        "preimenovani": sum(any({a, b} == {REJECTED, WITHDRAWN} for a, b in pairwise(p.groups)) for p in everything),
        "bez_autora": sum(not p.authors for p in everything),
    }
    for key, value in facts.items():
        out.number(f"podaci.{key}", value)

    gaps = [
        (p.git_day - p.resolution_day).days
        for p in decided
        if p.resolution_usable and p.resolution_day and p.git_day and not p.born_decided
    ]
    out.number("kasnjenje.n", len(gaps))
    out.number("kasnjenje.medijan", median(gaps))
    out.number("kasnjenje.max", max(gaps))
    out.number("kasnjenje.min", min(gaps))
    out.share("kasnjenje.tjedan", sum(abs(gap) <= 7 for gap in gaps), len(gaps))

    # Više odluka istog dana znak je naknadnog pospremanja, a ne stvarnih odluka tog dana.
    per_day = Counter(p.git_day for p in standards if not p.resolution_usable)
    bulk = {day for day, count in per_day.items() if count >= 4}
    affected = [p for p in standards if not p.resolution_usable and p.git_day in bulk]
    out.number("skupno.dani", len(bulk))
    out.number("skupno.pepovi", len(affected))
    out.table(
        "skupne-promjene",
        ("Dan", "Prihvaćeno", "Odbijeno", "Povučeno"),
        [[day.isoformat(), *(sum(p.git_day == day and p.outcome == g for p in affected) for g in DECIDED)]
         for day in sorted(bulk)],
    )  # fmt: skip
    rows = []
    for group in DECIDED:
        days = [p.days for p in standards if p.outcome == group and p.days is not None]
        clean = [p.days for p in standards if p.outcome == group and p.days is not None and p not in affected]
        rows.append([group, len(days), spread(days)[1], len(clean), spread(clean)[1]])
    out.table(
        "osjetljivost",
        ("Ishod", "n", "Medijan", "n bez skupnih dana", "Medijan bez skupnih dana"),
        rows,
    )


# Ručno provjereni PEP-ovi: različiti ishodi, razdoblja i vrste nepravilnosti.
CHECKED = (215, 242, 308, 380, 572, 654, 680, 708, 723, 820)


def samples(everything: list[Proposal], out: Results) -> None:
    """Ispisuje što je kôd izdvojio za ručno provjerene PEP-ove."""
    rows = []
    for p in everything:
        if p.number in CHECKED:
            path = " → ".join(f"{status} {day.isoformat()}" for day, status in p.timeline)
            decision = p.decision_day.isoformat() if p.decision_day else "–"
            source = "Resolution" if p.resolution_usable else "Git"
            rows.append([p.number, p.created.isoformat(), path, p.outcome, f"{decision} ({source})", p.days])
    out.table("provjera", ("PEP", "Created", "Statusi u povijesti", "Ishod", "Odluka", "Dana"), rows)
