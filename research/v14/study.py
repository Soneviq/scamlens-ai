"""Private v14 custodian CLI. Run with -B on a disconnected Linux host."""
import argparse
import csv
import re
import io
import json
import os
from pathlib import Path
import platform
import resource
import statistics
import sys
import time
from difflib import SequenceMatcher

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "v13"
sys.path.insert(0, str(OLD))
import evaluate as v
import offline

IDS = [f"m{i:02}" for i in range(1, 41)]
REVIEWS = ("review-1.json", "review-2.json")
FILES = ("cases.json", "settings.json", *REVIEWS, "first-1.json", "first-2.json")
SETTINGS = dict(stage1_hours=None, stage2_hours=None, working_days=None,
                independence_checked=False, fictional_checked=False,
                privacy_clear=False, safety_clear=False, model_revision=None)


def encode(data):
    return json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False)


def put(path, data):
    with path.open("x", encoding="utf-8") as f:
        f.write(data if isinstance(data, str) else encode(data))


def read(path):
    v.require(not path.is_symlink() and path.is_file(), "Missing private input")
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=v.unique_object)


def initialise(root):
    root.mkdir(mode=0o700)
    put(root / "cases.json", dict(author="", language="el", split="independent-v13",
        fictional=False, candidate_sha256=None, cases=dict.fromkeys(IDS, "")))
    put(root / "settings.json", SETTINGS)
    for i in (1, 2):
        put(root / f"first-{i}.json", dict(reviewer="", cases_sha256="", labels=dict.fromkeys(IDS, "")))
    for name in REVIEWS:
        put(root / name, dict(reviewer="", cases_sha256="", labels=dict.fromkeys(IDS, ""), approved=False))


def screen(cases):
    v.require(list(cases) == IDS, "Keep ordered IDs m01 through m40")
    prior = list(v.development_messages())
    for key, text in cases.items():
        v.require(type(text) is str and 0 < len(text) <= 2000, "Invalid message")
        value = v.fingerprint(text)
        v.require(re.search("[α-ω]{2}", value), "Greek text required")
        for other in prior:
            match = SequenceMatcher(None, value, other, autojunk=False)
            if match.quick_ratio() >= .88 and match.ratio() >= .88:
                raise v.ProtocolError("Duplicate or near match at " + key)
        prior.append(value)


def disagreements(left, right):
    return [k for k in IDS if left[k] != right[k]]


def first_pass(root, data):
    sha = offline.digest(root / "cases.json")
    labels, people = [], {data["author"]}
    for i in (1, 2):
        item = read(root / f"first-{i}.json")
        v.fields(item, "reviewer", "cases_sha256", "labels")
        who = item["reviewer"]
        v.require(v.identifier(who) and who not in people and item["cases_sha256"] == sha,
                  "Invalid first-pass roles or digest")
        people.add(who)
        votes = item["labels"]
        v.require(set(votes) == set(IDS) and all(x in ("payment", "control") for x in votes.values()),
                  "Incomplete first pass")
        labels.append(votes)
    return disagreements(*labels)


def budgets(cfg, frozen):
    v.fields(cfg, *SETTINGS)
    for key in ("independence_checked", "fictional_checked", "privacy_clear", "safety_clear"):
        v.require(cfg[key] is True, "Safeguards not confirmed")
    for key, cap in [("stage1_hours", 8), ("stage2_hours", 12), ("working_days", 5)]:
        n = cfg[key]
        v.require(type(n) in (float, int) and 0 <= n <= cap, "Resource cap exceeded")
    v.require(cfg["stage1_hours"] and cfg["working_days"], "Missing resource allocation")
    if frozen:
        v.require(cfg["stage2_hours"] and re.fullmatch("[0-9a-f]{40}", cfg["model_revision"] or ""),
                  "Missing model freeze")
    else:
        v.require(cfg["model_revision"] is None and cfg["stage2_hours"] == 0, "Rules-only plan required")


def validate(root):
    data = read(root / "cases.json")
    screen(data["cases"])
    conflicts = first_pass(root, data)
    _, frozen, rows = v.reviewed(root)
    budgets(read(root / "settings.json"), frozen)
    for i, name in enumerate(REVIEWS, 1):
        first, final = read(root / f"first-{i}.json"), read(root / name)
        v.require(first["reviewer"] == final["reviewer"], "Reviewer substitution")
        v.require(all(first["labels"][k] == final["labels"][k] for k in IDS if k not in conflicts),
                  "Unexpected relabelling")
    if conflicts:
        resolution = read(root / "resolution.json")
        v.require(set(resolution) == set(conflicts), "Resolution record incomplete")
        for k in conflicts:
            v.require(resolution[k] in ("live-request", "no-live-request") and
                      (resolution[k] == "live-request") == (final["labels"][k] == "payment"),
                      "Resolution inconsistent")
    if frozen:
        bundle = root / "candidate.bundle"
        v.require(not bundle.is_symlink() and offline.digest(bundle) == frozen, "Bundle mismatch")
    return rows, frozen


def manifest(root):
    paths = [root / name for name in FILES] + [HERE / "study.py", HERE / "offline.py"]
    paths += [OLD / name for name in ("evaluate.py", "baselines.py", "examples.js", "development.json")]
    if (root / "resolution.json").exists():
        paths.append(root / "resolution.json")
    return {"files": {p.name: offline.digest(p) for p in paths},
            "runtime": sys.version, "host": platform.machine(), "kernel": platform.release(),
            "policy": "v14", "candidate": offline.MODEL, "backend": offline.RUNTIME}


def verify(root, pin):
    lock = root / "freeze.json"
    v.require(pin and offline.digest(lock) == pin and read(lock) == manifest(root), "Freeze mismatch")


def score_case(truth, label):
    error = v.Errors()
    error.observe(truth, label)
    return dict(total=error.total, raw_fp=error.false_positives, raw_fn=error.false_negatives,
                adjusted_fp=error.adjusted_fp, adjusted_fn=error.adjusted_fn,
                invalid=error.invalid_outputs, abstained=error.abstentions)


def collect(rows, predict, model=False):
    audit = []
    for key, (text, truth) in zip(IDS, rows, strict=True):
        start = time.perf_counter_ns()
        cold = inferred = rss = None
        try:
            result = predict(text)
            if model:
                result, cold, inferred, rss = result
            status = "returned"
        except Exception:
            status, result = "failure", None
        elapsed = time.perf_counter_ns() - start
        label = result if type(result) is str and result in offline.LABELS else None
        audit.append(dict(id=key, score=score_case(truth, label), truth=truth, label=label, status=status, elapsed_ns=elapsed,
                          cold_overhead_ns=cold, inference_ns=inferred, worker_kib=rss))
        if model and status == "failure":
            # Never keep attempting inference after a worker/isolation failure.
            break
    return audit


def aggregate(records, rows, model=False):
    errors = v.Errors()
    for key, row, (_, truth) in zip(IDS, records, rows, strict=True):
        v.fields(row, "score", "id", "truth", "label", "status", "elapsed_ns", "cold_overhead_ns",
                 "inference_ns", "worker_kib")
        v.require(row["id"] == key and row["truth"] == truth and row["label"] in (*offline.LABELS, None)
                  and row["status"] in ("returned", "failure")
                  and (row["status"] == "returned" or row["label"] is None)
                  and type(row["elapsed_ns"]) is int and row["elapsed_ns"] >= 0, "Invalid audit")
        for field in ("cold_overhead_ns", "inference_ns", "worker_kib"):
            val = row[field]
            if model and row["status"] == "returned":
                v.require(type(val) is int and val >= 0, "Bad measurement")
            else:
                v.require(val is None, "Unexpected measurement")
        v.require(row["score"] == score_case(truth, row["label"]), "Case score mismatch")
        errors.observe(truth, row["label"])
    errors.validate()
    v.require(sum(r["score"]["total"] for r in records) == errors.total
              == errors.adjusted_fp + errors.adjusted_fn, "Score reconciliation failed")
    times = [r["elapsed_ns"] for r in records]
    metrics = dict(**v.asdict(errors), adjusted_fp=errors.adjusted_fp, adjusted_fn=errors.adjusted_fn,
                   total_errors=errors.total, cases=len(records), median_ns=statistics.median(times),
                   total_ns=sum(times), failures=sum(r["status"] == "failure" for r in records))
    if model:
        for field in ("cold_overhead_ns", "inference_ns", "worker_kib"):
            metrics["max_" + field] = max((r[field] or 0 for r in records))
    return errors, metrics


def reconcile(audit, rows, frozen):
    v.fields(audit, "records", "process_peak_kib")
    v.require(type(audit["process_peak_kib"]) is int and audit["process_peak_kib"] > 0, "Bad RSS")
    records = audit["records"]
    scores, metrics = {}, {}
    for name in v.BASELINES:
        scores[name], metrics[name] = aggregate(records[name], rows)
    winner = v.strongest(scores)
    best = scores[winner]
    candidate = None
    if frozen and best.total >= 3 and not any(m["failures"] for m in metrics.values()):
        candidate, metrics["candidate"] = aggregate(records["candidate"], rows, True)
    v.require(set(records) == set(metrics), "Unexpected method")
    outcome = v.decision(best, candidate)
    if not frozen and best.total >= 3:
        outcome = "rules_only_comparison_unavailable"
    if any(m["failures"] for m in metrics.values()):
        outcome = "blocked_execution_failure"
    return dict(methods=metrics, strongest=winner, decision=outcome,
                process_peak_kib=audit["process_peak_kib"])


def exports(report):
    table = io.StringIO()
    methods = report["methods"]
    keys = sorted(set.union(*(set(m) for m in methods.values())))
    writer = csv.DictWriter(table, fieldnames=["method", *keys])
    writer.writeheader()
    md = ["# Technical screening", "", "Decision code — " + report["decision"],
          "Strongest baseline — " + report["strongest"], "",
          "| Method | Errors | FP | FN | Adjusted FP | Adjusted FN | Abstain | Invalid |",
          "|---|---|---|---|---|---|---|---|"]
    for name, m in methods.items():
        writer.writerow(dict(method=name, **m))
        md.append(("| " + name + " | {total_errors} | {false_positives} | {false_negatives} | "
                   "{adjusted_fp} | {adjusted_fn} | {abstentions} | {invalid_outputs} |").format(**m))
    md += ["", "40 fictional Greek cases. Technical screening only. No deployment or commercial inference."]
    return {"results.json": encode(report), "results.csv": table.getvalue(), "report.md": "\n".join(md)}


def run(root, pin, check=False):
    verify(root, pin)
    v.require(not any(p.is_symlink() for p in root.iterdir()), "Private symlinks prohibited")
    rows, frozen = validate(root)
    attempt = root / "study.attempt"
    if not check:
        v.require(not any((root / p).exists() for p in ("model.attempt","audit.json","receipt.json","results.json","results.csv","report.md")), "Prior outputs present")
        put(attempt, pin)
        records, scores = {}, {}
        for name, fn in v.BASELINES.items():
            records[name] = collect(rows, fn)
            scores[name], _ = aggregate(records[name], rows)
        best = scores[v.strongest(scores)]
        failed = any(r["status"] == "failure" for group in records.values() for r in group)
        if frozen and best.total >= 3 and not failed:
            put(root / "model.attempt", pin)
            offline.invoke([sys.executable, "-IB", offline.__file__, "preflight",
                            str(root / "candidate.bundle"), frozen], "", offline.TIMEOUT)
            records["candidate"] = collect(rows, lambda t: offline.predict(
                root / "candidate.bundle", frozen, t), True)
        put(root / "audit.json", dict(records=records,
            process_peak_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss))
    v.require(attempt.read_text() == pin, "Attempt mismatch")
    report = reconcile(read(root / "audit.json"), rows, frozen)
    if "candidate" in report["methods"]:
        v.require((root / "model.attempt").read_text() == pin, "Model attempt mismatch")
    verify(root, pin)
    v.require(not any(p.is_symlink() for p in root.iterdir()), "Private symlinks prohibited")
    files = exports(report)
    if not check:
        for name, content in files.items():
            put(root / name, content)
        put(root / "receipt.json", {p: offline.digest(root / p) for p in [*files, "audit.json"]})
    receipt = read(root / "receipt.json")
    for name, content in files.items():
        v.require((root / name).read_bytes() == content.encode(), "Reconciliation failed")
    v.require(receipt == {p: offline.digest(root / p) for p in [*files, "audit.json"]}, "Receipt mismatch")
    print("Reconciled. Archive receipt digest privately", offline.digest(root / "receipt.json"))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["init","blind","conflicts","validate","freeze","run","check"])
    parser.add_argument("folder", type=Path)
    parser.add_argument("pin", nargs="?")
    args = parser.parse_args()
    os.umask(0o077)
    offline.isolate()
    root = args.folder.resolve()
    v.require(not root.is_relative_to(v.REPO) and not any((d / ".git" / "HEAD").exists() or (d / ".git").is_file()
              for d in [root, *root.parents]), "Outside kit and Git required")
    if args.action == "init":
        return initialise(root)
    v.require(root.is_dir() and not root.stat().st_mode & 0o077, "Private directory mode 700 required")
    if args.action == "blind":
        data = read(root / "cases.json")
        screen(data["cases"])
        put(root / "blind.json", dict(cases=data["cases"], cases_sha256=offline.digest(root / "cases.json")))
    elif args.action == "conflicts":
        print("Private disagreement IDs", first_pass(root, read(root / "cases.json")))
    elif args.action in ("validate", "freeze"):
        _, frozen = validate(root)
        if frozen:
            offline.invoke([sys.executable, "-IB", offline.__file__, "runtime"], "", 10)
        print("Validated")
        if args.action == "freeze":
            put(root / "freeze.json", manifest(root))
            print("Store separately", offline.digest(root / "freeze.json"))
    else:
        run(root, args.pin, args.action == "check")


if __name__ == "__main__":
    try:
        main()
    except (Exception, KeyboardInterrupt) as exc:
        reason = str(exc) if isinstance(exc, v.ProtocolError) else "Incomplete, cancelled or already attempted"
        sys.exit("Blocked. " + reason)
