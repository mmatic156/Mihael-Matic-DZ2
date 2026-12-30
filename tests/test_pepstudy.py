import unittest
from datetime import date

from pepstudy.headers import parse, parse_day, parse_people, parse_status
from pepstudy.metrics import Results, era_of
from pepstudy.output import fill
from pepstudy.proposals import ACCEPTED, DRAFT, REJECTED, Proposal, outcome_groups


def proposal(timeline, resolution_day=None):
    return Proposal(
        number=1, title="", status=timeline[-1][1], kind="Standards Track", topics=[],
        created=date(2020, 1, 1), authors=[], sponsors=[], delegates=[],
        has_resolution=resolution_day is not None, resolution_day=resolution_day, timeline=timeline,
    )  # fmt: skip


class HeaderTests(unittest.TestCase):
    def test_continuation_lines_and_end_of_header(self):
        fields = parse("PEP: 1\nAuthor: A B,\n  C D\nStatus: Draft\n\nType: ne\n")
        self.assertEqual(fields, {"pep": "1", "author": "A B, C D", "status": "Draft"})

    def test_people(self):
        self.assertEqual(
            parse_people("Fred L. Drake, Jr. <f at x>, Marc-Andre Lemburg,"),
            ["Fred L. Drake Jr.", "Marc-André Lemburg"],
        )

    def test_day_and_status(self):
        self.assertEqual(parse_day("`07-Mar-2023 <https://x>`__"), date(2023, 3, 7))
        self.assertIsNone(parse_day("https://mail.python.org/x"))
        self.assertEqual(parse_status("Incomplete"), "Draft")


class OutcomeTests(unittest.TestCase):
    def test_active_is_draft_unless_it_lasted(self):
        self.assertEqual(outcome_groups(["Active", "Rejected"]), [DRAFT, REJECTED])
        self.assertEqual(outcome_groups(["Draft", "Active"]), [DRAFT, ACCEPTED])
        self.assertEqual(outcome_groups(["Accepted", "Active", "Final"]), [ACCEPTED] * 3)

    def test_superseded_keeps_earlier_decision(self):
        self.assertEqual(outcome_groups(["Draft", "Rejected", "Superseded"])[-1], REJECTED)
        self.assertEqual(outcome_groups(["Draft", "Superseded"])[-1], "zamijenjen bez odluke")

    def test_decision_starts_last_run(self):
        p = proposal([
            (date(2020, 1, 1), "Draft"), (date(2020, 2, 1), "Accepted"),
            (date(2020, 3, 1), "Draft"), (date(2020, 4, 1), "Accepted"), (date(2020, 5, 1), "Final"),
        ])  # fmt: skip
        self.assertEqual(p.decision_day, date(2020, 4, 1))

    def test_relabelled_negative_decision_keeps_first_day(self):
        p = proposal([
            (date(2020, 1, 1), "Draft"), (date(2020, 2, 1), "Rejected"), (date(2024, 2, 1), "Withdrawn"),
        ])  # fmt: skip
        self.assertEqual((p.outcome, p.decision_day), ("povučen", date(2020, 2, 1)))

    def test_impossible_resolution_is_ignored(self):
        p = proposal([(date(2020, 1, 1), "Draft"), (date(2020, 1, 11), "Final")], date(2019, 1, 5))
        self.assertEqual(p.days, 10)

    def test_decided_on_arrival_has_no_duration(self):
        self.assertIsNone(proposal([(date(2020, 1, 11), "Rejected")]).days)


class OutputTests(unittest.TestCase):
    def test_fill_replaces_marked_numbers(self):
        results = Results()
        results.share("x", 1, 3)
        self.assertEqual(fill("Udio 9,9 %<!--=x-->.", results), "Udio 33,3 %<!--=x-->.")

    def test_misplaced_marker_is_an_error(self):
        with self.assertRaises(ValueError):
            fill("Udio <!--=x-->", Results())

    def test_era_boundaries(self):
        self.assertEqual(era_of(date(2019, 2, 3)), "Međurazdoblje")
        self.assertEqual(era_of(date(2019, 2, 4)), "Steering Council")


if __name__ == "__main__":
    unittest.main()
