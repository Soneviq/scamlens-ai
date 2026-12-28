"""Software tests only. No participants, independent corpus or model predictions."""
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from baselines import ABSTAIN, CONTROL, PAYMENT, contextual, keyword, verb
from evaluate import (HERE, Errors, ProtocolError, decision, evaluate,
                      measure, reviewed, strongest)


class RuleTests(unittest.TestCase):
    def test_development_only(self):
        for i, (text, expected) in enumerate(json.loads((HERE / "development.json").read_text())):
            with self.subTest(row=i):
                self.assertEqual(contextual(text), expected)

    def test_features_are_distinct(self):
        self.assertEqual(keyword("€"), PAYMENT)
        self.assertEqual(verb("€"), CONTROL)
        self.assertEqual(verb("Στείλε"), PAYMENT)
        self.assertEqual(keyword("Στείλε"), CONTROL)
        self.assertEqual(verb("προπληρώστε"), CONTROL)


class ScoringTests(unittest.TestCase):
    def test_disjoint_errors_and_measurement(self):
        def echo(token):
            if token == "exception":
                raise ValueError
            return token
        rows = [(PAYMENT, CONTROL), (CONTROL, PAYMENT), (ABSTAIN, CONTROL),
                ("exception", PAYMENT), (None, PAYMENT), ([], CONTROL),
                (PAYMENT, PAYMENT), (CONTROL, CONTROL)]
        errors, metrics = measure(rows, echo)
        self.assertEqual(errors, Errors(1, 1, 1, 3, 2, 2))
        self.assertEqual(metrics["adjusted_false_negatives"], 3)
        self.assertEqual(metrics["adjusted_false_positives"], 3)
        self.assertEqual(metrics["total_errors"], 6)
        self.assertEqual(metrics["cases"], 8)
        self.assertGreater(metrics["total_latency_ns"], 0)
        self.assertGreaterEqual(metrics["median_latency_ns"], 0)
        self.assertTrue(metrics["peak_python_bytes"] is None or metrics["peak_python_bytes"] > 0)

    def test_unresolved_control_blocks_apparent_gain(self):
        candidate = Errors()
        candidate.observe(CONTROL, ABSTAIN)
        self.assertEqual(decision(Errors(false_negatives=4), candidate),
                         "stop_insufficient_improvement")

    def test_invalid_payment_blocks_apparent_gain(self):
        candidate = Errors()
        candidate.observe(PAYMENT, None)
        self.assertEqual(decision(Errors(false_positives=4), candidate),
                         "stop_insufficient_improvement")

    def test_exact_gain_with_unresolved_payment(self):
        candidate = Errors()
        candidate.observe(PAYMENT, ABSTAIN)
        self.assertEqual(decision(Errors(false_negatives=4), candidate),
                         "technical_threshold_met")

    def test_raw_regression_still_blocks(self):
        for truth, wrong in ((CONTROL, PAYMENT), (PAYMENT, CONTROL)):
            base, candidate = Errors(), Errors()
            for _ in range(4):
                base.observe(truth, ABSTAIN)
            candidate.observe(truth, wrong)
            self.assertEqual(decision(base, candidate), "stop_insufficient_improvement")

    def test_missing_direction_blocks_decision(self):
        with self.assertRaises(ProtocolError):
            decision(Errors(4), Errors(abstentions=1))
        with self.assertRaises(ProtocolError):
            decision(Errors(invalid_outputs=1))

    def test_two_unresolved_cases_stop_without_double_counting(self):
        base = Errors()
        base.observe(CONTROL, None)
        base.observe(PAYMENT, ABSTAIN)
        self.assertEqual(base.total, 2)
        self.assertEqual(decision(base), "stop_baseline_sufficient")

    def test_ties(self):
        scores = {"keyword": Errors(0, 3), "verb": Errors(1, 2), "contextual": Errors(1, 2)}
        self.assertEqual(strongest(scores), "contextual")
        scores["keyword"] = Errors(0, 1)
        self.assertEqual(strongest(scores), "keyword")

    def test_proposed_thresholds_on_counts_only(self):
        for n in range(3):
            self.assertEqual(decision(Errors(n)), "stop_baseline_sufficient")
        self.assertEqual(decision(Errors(3)), "one_frozen_model_permitted")
        self.assertEqual(decision(Errors(2, 1), Errors()), "technical_threshold_met")
        for counts in (Errors(3), Errors(0, 3), Errors(2, 2), Errors(2, 1, 1, 0, 1, 0), Errors(1, 2, 0, 1, 0, 1)):
            self.assertEqual(decision(Errors(2, 2, 1, 1, 1, 1), counts), "stop_insufficient_improvement")


class ValidationTests(unittest.TestCase):
    """Numbered schema sentinels in a temporary directory, never evaluation data."""
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.folder = Path(directory.name)
        self.cases = {str(i): f"δοκιμή {i}" for i in range(40)}
        self.labels = {k: PAYMENT if int(k) < 20 else CONTROL for k in self.cases}
        self.data = dict(author="unit", fictional=True, language="el", split="independent-v13",
                         candidate_sha256=None, cases=self.cases)

    def write_fixture(self):
        raw = json.dumps(self.data).encode()
        (self.folder / "cases.json").write_bytes(raw)
        for i in (1, 2):
            review = dict(reviewer=f"test{i}", approved=True,
                          cases_sha256=hashlib.sha256(raw).hexdigest(), labels=self.labels)
            (self.folder / f"review-{i}.json").write_text(json.dumps(review))

    def test_structure(self):
        self.write_fixture()
        self.assertEqual(len(reviewed(self.folder)[2]), 40)

    def test_size_composition_and_origin(self):
        for override in (dict(fictional=False), dict(split="development"), dict(language="en"),
                         dict(cases={"0": "δοκιμή"}), dict(candidate_sha256="changed")):
            with self.subTest(field=next(iter(override))):
                before = self.data
                self.data = {**before, **override}
                self.write_fixture()
                with self.assertRaises(ProtocolError):
                    evaluate(self.folder)
                self.data = before
        self.labels["0"] = CONTROL
        self.write_fixture()
        with self.assertRaises(ProtocolError):
            evaluate(self.folder)

    def test_duplicates_non_greek_and_development_leakage(self):
        for text in ("ΔΟΚΙΜΗ 1!", "only English", "Μην πληρώσεις το τέλος.",
                     "Πληρώστε εδώ 2,40 € για την αποδέσμευσή του."):
            self.cases["0"] = text
            self.write_fixture()
            with self.assertRaises(ProtocolError):
                evaluate(self.folder)

    def test_missing_stale_or_conflicting_reviews_block_before_scoring(self):
        self.write_fixture()
        path = self.folder / "review-2.json"
        original = json.loads(path.read_text())
        path.unlink()
        with self.assertRaises(FileNotFoundError):
            evaluate(self.folder)
        swapped = {**self.labels, "0": CONTROL, "20": PAYMENT}
        for change in (dict(reviewer="unit"), dict(reviewer="test1"), dict(approved=False),
                       dict(cases_sha256="stale"), dict(labels=swapped), dict(labels={})):
            path.write_text(json.dumps({**original, **change}))
            with self.assertRaises(ProtocolError):
                evaluate(self.folder)

    def test_no_candidate_loading_on_early_stop(self):
        # Exercise only the branch condition with structural tokens.
        for i in range(20):
            self.cases[str(i)] += " €"
        self.write_fixture()
        def forbidden(_):
            self.fail("loader called after stop")
        self.assertEqual(evaluate(self.folder, forbidden)["decision"], "stop_baseline_sufficient")

    def test_freeze_and_single_attempt(self):
        def failing_loader(_):
            raise RuntimeError("no implementation")
        self.data["candidate_sha256"] = hashlib.sha256(b"unit").hexdigest()
        self.write_fixture()
        bundle = self.folder / "candidate.bundle"
        bundle.write_bytes(b"mismatch")
        with self.assertRaises(ProtocolError):
            evaluate(self.folder, failing_loader)
        bundle.write_bytes(b"unit")
        with self.assertRaises(RuntimeError):
            evaluate(self.folder, failing_loader)
        with self.assertRaises(FileExistsError):
            evaluate(self.folder, failing_loader)


if __name__ == "__main__":
    unittest.main()
