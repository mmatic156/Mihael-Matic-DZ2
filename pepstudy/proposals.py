"""Spajanje fiksiranog zaglavlja i Git povijesti u jedan zapis po PEP-u."""

import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import date

from pepstudy import gitrepo, headers
from pepstudy.config import NOT_A_PERSON, PERSON_ALIASES

ACCEPTED, REJECTED, WITHDRAWN = DECIDED = ("prihvaćen", "odbijen", "povučen")
DRAFT, DEFERRED, REPLACED, OUTSIDE = ("nacrt", "odgođen", "zamijenjen bez odluke", "izvan skupa")
DIRECT = {
    "Accepted": ACCEPTED, "Final": ACCEPTED, "Provisional": ACCEPTED,
    "Rejected": REJECTED, "Withdrawn": WITHDRAWN,
    "Deferred": DEFERRED, "Draft": DRAFT,
}  # fmt: skip


def outcome_groups(statuses: list[str]) -> list[str]:
    """Prevodi slijed statusa u slijed ishoda, uzimajući u obzir što je status tada značio."""
    groups: list[str] = []
    for status in statuses:
        previous = groups[-1] if groups else DRAFT
        if status == "Superseded":
            # Zamijenjen može biti i odbijen PEP (215) i PEP o kojem nikad nije odlučeno (433).
            group = previous if previous in DECIDED else REPLACED
        elif status == "Active":
            # "Active" je dugo bio i početni status nacrta; prihvaćanje znači samo ako je to
            # i današnji status ili ako slijedi nakon prihvaćanja (508).
            accepted = statuses[-1] == "Active" or previous == ACCEPTED
            group = ACCEPTED if accepted else DRAFT
        else:
            group = DIRECT[status]
        groups.append(group)
    return groups


@dataclass
class Proposal:
    """Jedan PEP s poljima potrebnima za mjerenje."""

    number: int
    title: str
    status: str
    kind: str
    topics: list[str]
    created: date
    authors: list[str]
    sponsors: list[str]
    delegates: list[str]
    has_resolution: bool
    resolution_day: date | None
    # Slijed (dan, status) bez uzastopnih ponavljanja.
    timeline: list[tuple[date, str]] = field(default_factory=list)

    @property
    def groups(self) -> list[str]:
        """Ishod nakon svake promjene statusa."""
        return outcome_groups([status for _, status in self.timeline])

    @property
    def outcome(self) -> str:
        """Skupina ishoda kojoj PEP danas pripada."""
        return self.groups[-1] if self.status in headers.STATUSES else OUTSIDE

    @property
    def decided(self) -> bool:
        """Je li donesena odluka (prihvaćanje, odbijanje ili povlačenje)."""
        return self.outcome in DECIDED

    @property
    def born_decided(self) -> bool:
        """Je li PEP u repozitorij ušao s već donesenom odlukom."""
        return self.decided and set(self.groups) == {self.outcome}

    @property
    def resolution_usable(self) -> bool:
        """Datum odluke prije nastanka PEP-a očit je tipfeler (820)."""
        return self.resolution_day is not None and self.resolution_day >= self.created

    @property
    def git_day(self) -> date | None:
        """Dan kada je počeo posljednji neprekinuti niz današnjeg ishoda."""
        if not self.decided:
            return None
        start = self.timeline[-1][0]
        for (day, _), group in zip(reversed(self.timeline), reversed(self.groups), strict=True):
            # Izravna zamjena Rejected i Withdrawn naknadno je preimenovanje iste odluke (242).
            relabelled = {group, self.outcome} == {REJECTED, WITHDRAWN}
            if group != self.outcome and not relabelled:
                break
            start = day
        return start

    @property
    def decision_day(self) -> date | None:
        """Datum iz polja Resolution, a ako nije upotrebljiv, promjena statusa u Gitu."""
        if not self.decided:
            return None
        return self.resolution_day if self.resolution_usable else self.git_day

    @property
    def days(self) -> int | None:
        """Dani od nastanka do odluke ili None kada se trajanje ne može izmjeriti."""
        if self.decision_day is None or (self.born_decided and not self.resolution_usable):
            return None
        elapsed = (self.decision_day - self.created).days
        return elapsed if elapsed >= 0 else None


def _status_timelines() -> tuple[dict[int, list[tuple[date, str]]], Counter[str]]:
    timelines: dict[int, list[tuple[date, str]]] = defaultdict(list)
    notes: Counter[str] = Counter()
    for number, day, text in gitrepo.versions():
        notes["versions"] += 1
        raw = headers.parse(text).get("status", "")
        status = headers.parse_status(raw)
        if status not in headers.STATUSES:
            notes["versions_skipped"] += 1
            continue
        if raw in headers.OLD_STATUSES:
            notes["versions_renamed"] += 1
        if not timelines[number] or timelines[number][-1][1] != status:
            timelines[number].append((day, status))
    return timelines, notes


def load() -> tuple[list[Proposal], Counter[str]]:
    """Učitava sve PEP-ove i brojače čišćenja."""
    timelines, notes = _status_timelines()
    proposals = []
    for number, text in gitrepo.snapshot().items():
        fields = headers.parse(text)
        created = headers.parse_day(fields["created"])
        if created is None:
            raise ValueError(f"PEP {number}: nečitljiv datum {fields['created']!r}")
        status = headers.parse_status(fields["status"])
        if status in headers.STATUSES and timelines[number][-1][1] != status:
            raise ValueError(f"PEP {number}: povijest ne završava statusom iz snimke")
        resolution = fields.get("resolution", "")
        delegate = fields.get("pep-delegate") or fields.get("bdfl-delegate", "")
        people = " ".join(fields.get(key, "") for key in ("author", "sponsor", "pep-delegate", "bdfl-delegate"))
        notes["alias"] += any(name in people for name in PERSON_ALIASES)
        notes["suffix"] += "Jr." in people
        notes["not_a_person"] += any(name in people for name in NOT_A_PERSON)
        notes["empty_delegate"] += ("pep-delegate" in fields or "bdfl-delegate" in fields) and not delegate
        proposals.append(
            Proposal(
                number=number,
                title=fields["title"],
                status=status,
                kind=fields["type"],
                topics=[t for t in re.split(r",\s*", fields.get("topic", "")) if t],
                created=created,
                authors=headers.parse_people(fields["author"]),
                sponsors=headers.parse_people(fields.get("sponsor", "")),
                delegates=headers.parse_people(delegate),
                has_resolution=bool(resolution),
                resolution_day=headers.parse_day(resolution),
                timeline=timelines[number],
            )
        )
    return proposals, notes
