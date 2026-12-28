"""Offline v13 protocol. Only aggregate metrics leave this process."""
import argparse
import hashlib
import json
import re
import statistics
import time
import tracemalloc
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Callable, Protocol

from baselines import ABSTAIN, BASELINES, CONTROL, PAYMENT, normalise

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]


class ProtocolError(ValueError):
    """Fixed diagnostic only. Never include a message, label or identifier."""


def require(condition, reason):
    if not condition:
        raise ProtocolError(reason)


def unique_object(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), "Duplicate JSON key")
    return result


def fields(obj, *keys):
    require(type(obj) is dict and obj.keys() == set(keys), "Unexpected file structure")


def private_file(path):
    resolved = path.resolve(strict=True)
    require(resolved.is_file() and not resolved.is_relative_to(REPO), "Use private files outside Git")
    return resolved


def fingerprint(text):
    return "".join(c for c in normalise(text) if c.isalnum())


def development_messages():
    examples = (HERE / "examples.js").read_text(encoding="utf-8")
    examples = json.loads(examples.split("export default ", 1)[1].strip().removesuffix(";"))
    known = [row[0] for row in json.loads((HERE / "development.json").read_text(encoding="utf-8"))]
    for example in examples:
        for translation in example.values():
            known.extend([translation["request"], translation["opening"] + " " + translation["request"]])
    return {fingerprint(text) for text in known}


def identifier(value):
    return type(value) is str and re.fullmatch(r"[a-z0-9_-]{1,48}", value)


def reviewed(folder):
    raw = private_file(folder / "cases.json").read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    data = json.loads(raw.decode("utf-8"), object_pairs_hook=unique_object)
    fields(data, "author", "fictional", "language", "split", "cases", "candidate_sha256")
    require(identifier(data["author"]) and data["fictional"] is True
            and data["language"] == "el" and data["split"] == "independent-v13",
            "Independent fictional Greek set required")
    frozen = data["candidate_sha256"]
    require(frozen is None or (type(frozen) is str and re.fullmatch("[0-9a-f]{64}", frozen)),
            "Invalid candidate freeze")
    cases = data["cases"]
    require(type(cases) is dict and len(cases) == 40, "Exactly 40 cases required")
    seen = development_messages()
    for key, text in cases.items():
        require(identifier(key) and type(text) is str and 0 < len(text) <= 2000,
                "Invalid case ID or message")
        canonical = fingerprint(text)
        require(re.search("[α-ω]{2}", canonical), "Greek text required")
        require(canonical not in seen, "Duplicate or development text")
        seen.add(canonical)

    reviewers = {data["author"]}
    agreed = None
    for name in ("review-1.json", "review-2.json"):
        review = json.loads(private_file(folder / name).read_text(encoding="utf-8"),
                            object_pairs_hook=unique_object)
        fields(review, "reviewer", "approved", "cases_sha256", "labels")
        reviewer = review["reviewer"]
        require(identifier(reviewer) and reviewer not in reviewers and review["approved"] is True,
                "Separate independent approvals required")
        reviewers.add(reviewer)
        require(review["cases_sha256"] == digest, "Review does not match frozen cases")
        labels = review["labels"]
        require(type(labels) is dict and labels.keys() == cases.keys(), "Incomplete labels")
        values = list(labels.values())
        require(values.count(PAYMENT) == values.count(CONTROL) == 20, "Require 20 of each label")
        require(agreed is None or agreed == labels, "Resolve all independent disagreements first")
        agreed = labels
    return digest, frozen, [(text, agreed[key]) for key, text in cases.items()]


@dataclass
class Errors:
    false_positives: int = 0
    false_negatives: int = 0
    abstentions: int = 0
    invalid_outputs: int = 0

    # A second view of abstentions and invalid outputs, never extra errors.
    unresolved_payments: int = 0
    unresolved_controls: int = 0

    @property
    def total(self):
        return self.false_positives + self.false_negatives + self.abstentions + self.invalid_outputs

    @property
    def adjusted_fn(self):
        return self.false_negatives + self.unresolved_payments

    @property
    def adjusted_fp(self):
        return self.false_positives + self.unresolved_controls

    def validate(self):
        require(all(type(n) is int and n >= 0 for n in asdict(self).values())
                and self.unresolved_payments + self.unresolved_controls
                == self.abstentions + self.invalid_outputs,
                "Inconsistent directional error counts")

    def observe(self, truth, output):
        require(truth in (PAYMENT, CONTROL), "Invalid reference label")
        if type(output) is not str or output not in (PAYMENT, CONTROL, ABSTAIN):
            self.invalid_outputs += 1
        elif output == ABSTAIN:
            self.abstentions += 1
        else:
            if truth != output:
                if output == PAYMENT:
                    self.false_positives += 1
                else:
                    self.false_negatives += 1
            return
        if truth == PAYMENT:
            self.unresolved_payments += 1
        else:
            self.unresolved_controls += 1


def measure(rows, predict):
    errors = Errors()
    durations = []
    # Trace the inference loop only. Never replace a caller's existing trace.
    trace = not tracemalloc.is_tracing()
    if trace:
        tracemalloc.start()
    try:
        for text, truth in rows:
            start = time.perf_counter_ns()
            try:
                output = predict(text)
            except Exception:
                output = None
            durations.append(time.perf_counter_ns() - start)
            errors.observe(truth, output)
        peak = tracemalloc.get_traced_memory()[1] if trace else None
    finally:
        if trace:
            tracemalloc.stop()
    errors.validate()
    return errors, {
        "adjusted_false_positives": errors.adjusted_fp,
        "adjusted_false_negatives": errors.adjusted_fn,
        **asdict(errors), "total_errors": errors.total, "cases": len(rows),
        "median_latency_ns": statistics.median(durations),
        "total_latency_ns": sum(durations), "peak_python_bytes": peak,
    }


def strongest(scores):
    return min(scores, key=lambda name: (scores[name].total, scores[name].false_negatives,
                                        scores[name].false_positives, list(BASELINES).index(name)))


def decision(best, candidate=None):
    best.validate()
    if best.total <= 2:
        return "stop_baseline_sufficient"
    if candidate is None:
        return "one_frozen_model_permitted"
    candidate.validate()
    if (best.total - candidate.total >= 3
            and candidate.false_positives <= best.false_positives
            and candidate.false_negatives <= best.false_negatives
            and candidate.adjusted_fp <= best.adjusted_fp
            and candidate.adjusted_fn <= best.adjusted_fn):
        return "technical_threshold_met"
    return "stop_insufficient_improvement"


class LocalAdapter(Protocol):
    """Future trusted offline loader. No implementation or model is bundled."""
    def __call__(self, bundle: Path) -> Callable[[str], str]: ...


def evaluate(folder: Path, load: LocalAdapter | None = None):
    digest, frozen, rows = reviewed(folder)
    scores, metrics = {}, {}
    for name, predict in BASELINES.items():
        scores[name], metrics[name] = measure(rows, predict)
    winner = strongest(scores)
    best = scores[winner]
    report = {"cases_sha256": digest, "baselines": metrics, "strongest": winner,
              "decision": decision(best)}
    if best.total <= 2 or load is None:
        return report

    require(frozen is not None, "No model was frozen with this set")
    bundle = private_file(folder / "candidate.bundle")
    with bundle.open("rb") as stream:
        actual = hashlib.file_digest(stream, "sha256").hexdigest()
    require(actual == frozen, "Frozen bundle mismatch")
    # Exclusive creation reserves the one attempt even if loading or execution fails.
    attempt = folder / "model.attempt"
    require(not attempt.resolve().is_relative_to(REPO), "Private attempt record required")
    with attempt.open("x", encoding="ascii") as marker:
        marker.write(digest + " " + frozen + "\n")
    predict = load(bundle)
    require(callable(predict), "Local inference interface missing")
    candidate, report["candidate"] = measure(rows, predict)
    report["candidate_sha256"] = frozen
    report["decision"] = decision(best, candidate)
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Private reviewed evaluation directory")
    args = parser.parse_args()
    try:
        print(json.dumps(evaluate(args.folder), indent=2))
    except ProtocolError as error:
        parser.exit(2, f"Blocked: {error}\n")
    except (ValueError, OSError, RecursionError):
        parser.exit(2, "Blocked: missing or unreadable evaluation material\n")
