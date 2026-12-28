"""Engineering QA. Structural tokens only. Never issue independent review evidence."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import study as s
import offline

ROWS = [("δοκιμή", "control")] * 20 + [("πληρώστε", "payment")] * 20
ERROR = s.v.ProtocolError


class Software(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "blank"
        s.initialise(self.root)

    def test_blank_blocked(self):
        with self.assertRaises(ERROR):
            s.validate(self.root)

    def test_missing(self):
        with self.assertRaises(ERROR):
            s.read(self.root / "no")

    def test_duplicate_keys(self):
        p = self.root / "invalid"
        s.put(p, '{"a":1,"a":2}')
        with self.assertRaises(ERROR):
            s.read(p)

    def test_screen(self):
        for other in ("Μήνυμα δοκιμής ελέγχου", "Μήνυμα δοκιμής ελέγχου!", "Μήνυμα δοκιμής ελέγχων"):
            cases = dict.fromkeys(s.IDS, "")
            cases.update(m01="Μήνυμα δοκιμής ελέγχου", m02=other)
            with self.assertRaisesRegex(ERROR, "near match at m02"):
                s.screen(cases)

    def test_leakage(self):
        with self.assertRaisesRegex(ERROR, "near match at m01"):
            s.screen(dict.fromkeys(s.IDS, "Μην πληρώσεις το τέλος."))

    def test_conflict_detection(self):
        # Exercise only the pure disagreement function.
        a = dict.fromkeys(s.IDS, "control")
        b = dict(a, m05="payment")
        self.assertEqual(s.disagreements(a, b), ["m05"])

    def test_freeze_changes(self):
        lock = self.root / "freeze.json"
        s.put(lock, s.manifest(self.root))
        pin = offline.digest(lock)
        s.verify(self.root, pin)
        with self.assertRaises(ERROR):
            s.verify(self.root, "wrong")
        (self.root / "settings.json").write_text("{}")
        with self.assertRaises(ERROR):
            s.verify(self.root, pin)

    def test_caps_and_safety(self):
        cfg = {key: True for key in s.SETTINGS}
        cfg.update(stage1_hours=8, stage2_hours=12, working_days=5, model_revision="0"*40)
        s.budgets(cfg, True)
        for key, value in [("stage1_hours",9), ("working_days",6), ("stage2_hours",13),
                           ("privacy_clear",False), ("safety_clear",False)]:
            with self.assertRaises(ERROR):
                s.budgets({**cfg, key:value}, True)

    def test_private_export_integrity_and_replay(self):
        # Bypass intake entirely for the export plumbing test. No reviewer records.
        lock = self.root / "freeze.json"
        s.put(lock, s.manifest(self.root))
        pin = offline.digest(lock)
        with patch.object(s, "validate", return_value=(ROWS, None)), patch("builtins.print"):
            s.run(self.root, pin)
            s.run(self.root, pin, True)
            for name in ("results.json","results.csv","report.md","audit.json"):
                self.assertNotIn("δοκιμή", (self.root / name).read_text())
            with self.assertRaises((FileExistsError, ERROR)):
                s.run(self.root, pin)
            (self.root / "results.csv").write_text("changed")
            with self.assertRaises(ERROR):
                s.run(self.root, pin, True)

    def test_invalid_and_exception(self):
        def broken(text):
            raise RuntimeError(text)
        for fn in (broken, lambda _: [], lambda _: "abstain"):
            log = s.collect(ROWS, fn)
            errors, _ = s.aggregate(log, ROWS)
            self.assertEqual((errors.total, errors.adjusted_fp, errors.adjusted_fn), (40,20,20))
            self.assertNotIn("δοκιμή", str(log))

    def test_wrong_order_and_missing(self):
        log = s.collect(ROWS, s.v.BASELINES["keyword"])
        for bad in (log[::-1], log[:-1]):
            with self.assertRaises(ValueError):
                s.aggregate(bad, ROWS)

    def test_offline(self):
        offline.invoke([sys.executable, "-IB", offline.__file__, "probe"], "", 5)

    def test_adapter_schema(self):
        for val in ("payment","abstain","control","yes",None,{}):
            with patch.object(offline, "invoke", return_value=json.dumps([val,0,1])):
                label, *_ = offline.predict(None, "", "")
                self.assertEqual(label, val if val in offline.LABELS else None)
        with patch.object(offline, "invoke", return_value="{}"), self.assertRaises(ValueError):
            offline.predict(None, "", "")

    def test_timeout(self):
        with self.assertRaises(subprocess.TimeoutExpired):
            offline.invoke([sys.executable,"-c","import time;time.sleep(3)"],"",.1)

    def test_cancel(self):
        with patch("subprocess.Popen.communicate",side_effect=KeyboardInterrupt), self.assertRaises(KeyboardInterrupt):
            offline.invoke([sys.executable,"-c","pass"],"",2)

    def test_constrained_backend_fixture(self):
        from unittest.mock import Mock
        backend = Mock(__version__=offline.RUNTIME)
        file = self.root / "settings.json"
        with patch.dict(sys.modules, {"llama_cpp":backend}):
            for value, reason, expected in (("control","stop","control"), ("extra","stop",None),
                                            ("payment","length",None), ("abstain","stop","abstain")):
                backend.Llama.return_value.return_value = {
                    "choices":[{"text":value,"finish_reason":reason}]}
                label, _ = offline.classify("<|im_start|>", file, offline.digest(file))
                self.assertEqual(label, expected)
                self.assertEqual(backend.Llama.call_args.kwargs["n_gpu_layers"], 0)

    def test_case_score_tamper(self):
        audit = s.collect(ROWS, s.v.BASELINES["keyword"])
        audit[0]["score"]["total"] = 42
        with self.assertRaises(ERROR):
            s.aggregate(audit, ROWS)

    def test_failure_stops_worker(self):
        with patch.object(offline, "predict", side_effect=TimeoutError) as worker:
            audit = s.collect(ROWS, worker, True)
            self.assertEqual(worker.call_count, 1)
            self.assertEqual(audit[0]["score"]["invalid"], 1)
            with self.assertRaises(ValueError):
                s.aggregate(audit, ROWS, True)

    def test_bad_bundle_redaction(self):
        with self.assertRaises(RuntimeError) as error:
            offline.predict(self.root / "cases.json","wrong","sensitive fixture")
        self.assertNotIn("sensitive", str(error.exception))
