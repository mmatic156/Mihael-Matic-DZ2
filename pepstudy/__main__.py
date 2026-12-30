"""Pokretanje cijele analize: python3 -m pepstudy."""

import argparse
import sys

from pepstudy import gitrepo, metrics, output, proposals
from pepstudy.config import PEPS_COMMIT, RESULTS, ROOT


def main() -> int:
    """Izračunava rezultate i provjerava podudaraju li se s njima dokumenti."""
    parser = argparse.ArgumentParser(prog="pepstudy", description=__doc__)
    parser.add_argument("--update", action="store_true", help="upiši izračunate brojke u dokumente")
    update = parser.parse_args().update
    # Ispis sadrži hrvatske znakove, a kontejneri često nemaju postavljen UTF-8 locale.
    sys.stdout.reconfigure(encoding="utf-8")

    print(f"Snimka: python/peps {PEPS_COMMIT}")
    gitrepo.ensure_clone()
    pinned = gitrepo.pinned_day()
    everything, notes = proposals.load()
    results = metrics.Results()
    metrics.outcomes(everything, results)
    metrics.timing(everything, results)
    metrics.windowed(everything, pinned, results)
    metrics.participation(everything, pinned, results)
    metrics.deciders(everything, results)
    metrics.quality(everything, notes, gitrepo.history_facts(), results)
    metrics.samples(everything, results)
    output.write(results, everything)
    print((RESULTS / "results.md").read_text(encoding="utf-8"))

    changed = output.outdated(results, update=update)
    if changed and not update:
        print("NE PODUDARA SE s ispisom:", *changed)
        return 1
    print(f"Rezultati su u {RESULTS.relative_to(ROOT)}/; brojke u README.md i docs/report.md se podudaraju.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
