"""Recompute D08 from message text and check the recorded predictions."""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "v13"))
from baselines import CONTROL, PAYMENT, contextual, keyword, verb


def main():
    with (HERE / "D08_English_cases.csv").open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))

    expected = {f"{i}{suffix}": label for i in range(1, 21)
                for suffix, label in (("a", PAYMENT), ("b", CONTROL))}
    if len(rows) != 40 or {r["ID"]: r["Intended"] for r in rows} != expected:
        raise SystemExit("Expected 20 D08 pairs, each with a request and a control.")

    discrepancies = []
    for rule in (keyword, verb, contextual):
        missed = alerts = 0
        for row in rows:
            prediction = rule(row["Text"])
            if prediction not in (PAYMENT, CONTROL) or prediction != row[rule.__name__]:
                discrepancies.append(f"{rule.__name__} {row['ID']} returned {prediction}")
            if prediction != row["Intended"]:
                if row["Intended"] == PAYMENT:
                    missed += 1
                else:
                    alerts += 1
        print(f"{rule.__name__}: {missed} missed, {alerts} false alerts, {missed + alerts}/40 errors")
    if discrepancies:
        raise SystemExit("\n".join(discrepancies))


if __name__ == "__main__":
    main()
