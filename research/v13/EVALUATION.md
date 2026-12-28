# Proposed independent evaluation

**Status — pending.** No independent set, reviewer approvals, model or evaluation results are included. Development tests and numbered software fixtures cannot establish comparative performance.

## 1. Lock the question and procedure

Does the message itself ask the recipient to pay or transfer money now or as a next step? The label describes a request regardless of whether it is genuine. A control can still be dangerous.

- Use `payment` for direct or indirect requests to send money, including a fee to obtain a refund. In a multi-clause message, any live request counts.
- Use `control` for receipts, informational prices, cancellation or refund notices, negated instructions and quotations without a live demand. A request for a code alone is a control for this narrow task.
- Independently author 40 distinct fictional Greek messages, exactly 20 per class. Mix topics and difficulty across both classes. Include hard negatives, decimal amounts, mixed clauses and examples without symbols. Randomise the order once, use neutral IDs and freeze the file. Do not select or replace items based on algorithm output.
- Keep authors, reviewers and development work separate. Screen out the prototype, development examples, translated copies, paraphrases, testing templates and real messages. Record custody, revision, review dates and independence privately. The script checks exact normalised overlap against the development list and walkthrough requests and messages. Its Greek character check cannot certify language, meaning, independence or fiction.
- Freeze the Git revision, Python version, OS, CPU, memory, power mode and any future runtime and inference settings before revealing labels to the scorer. Use the same order and host for every method. Do not tune on this set. A changed procedure requires a new untouched set.

## 2. Prepare private files

Use UTF-8 JSON outside the repository and every served directory. These are field specifications only. No labels have been assigned here.

| File | Required keys and types |
| --- | --- |
| `cases.json` | `author` pseudonymous code, `fictional` true, `language` "el", `split` "independent-v13", `cases` object mapping 40 IDs to strings of 1–2000 characters, `candidate_sha256` null or a single lowercase SHA-256 digest |
| `review-1.json` and `review-2.json` | Each has a distinct `reviewer` code different from the author, `approved` true, `cases_sha256` digest of the exact case file bytes and `labels` object mapping the same 40 IDs to "payment" or "control" |

Codes and IDs use 1–48 lowercase ASCII letters, digits, underscores or hyphens. No extra fields or duplicate keys. Obtain the case digest with `sha256sum cases.json` inside the private directory. Any byte change invalidates both approvals.

Two reviewers independently label the messages without access to the implementations, predictions, class totals or each other's answers. Preserve first-pass disagreements privately. Resolve differences against the definition before scoring and obtain both final approvals. Do not pressure reviewers to meet the quota. If unresolved or unbalanced, stop and prepare a fresh reviewed set before any scoring. The two-file requirement is a v13 engineering safeguard. Codes and booleans alone cannot verify real independence.

## 3. Run rules offline

Run with Python 3.11+ from `research/v13`. The folder argument is the absolute path of the private directory.

```sh
python3 -B evaluate.py "$PRIVATE_EVALUATION_DIR"
```

Invalid or missing inputs exit with status 2 and no metrics. On success stdout contains aggregate JSON. Store it privately with the exact code revision and hardware record. Do not publish case text, reviewer details or per-case outputs. The command never loads a model.

| Method | Signal |
| --- | --- |
| keyword | Currency symbols, codes or monetary words anywhere, including payment language. |
| verb | Whole-word payment or transfer verb forms without context. |
| contextual | Strip paired quotations, abstain on recognised unbalanced quotes, split clauses while preserving decimal separators, check nearby negation and distinguish direct demands from closed events. Transfer verbs need subsequent monetary evidence. |

All methods case-fold and remove combining marks. These are transparent heuristics. The contextual method has no guaranteed advantage.

## 4. Count errors and apply the proposed gate

Each predictor returns exactly one of `payment`, `control` or `abstain`. One message contributes at most one error.

| Outcome | Count |
| --- | --- |
| Control predicted as payment | False positive (FP) |
| Payment predicted as control | False negative (FN) |
| Explicit abstain on either label | Abstention |
| Other output, empty value, non-string or prediction exception | Invalid output |

Total errors = FP + FN + abstentions + invalid outputs. Rank by fewest total errors, then fewer FN, then fewer FP. Exact ties favour contextual, verb, then keyword in that fixed order. The tie rule is a proposed design choice. Keep every baseline's counts.

For each method, also split abstentions and invalid outputs by the reference label. Adjusted FN = raw FN + unresolved payments. Adjusted FP = raw FP + unresolved controls. These are conservative screening counts. An unresolved control is still reported separately from an actual false alarm. Do not add these counts to the total again. Incomplete attribution blocks scoring.

1. **0–2 total errors** for the strongest baseline → stop. No candidate loading.
2. **3 or more** → permit only one frozen local model, assuming privacy, resource and freeze checks pass. No model is required. If unavailable, record comparison pending.
3. **Continue technical investigation only** if the candidate makes at least three fewer total errors with raw FP, raw FN, adjusted FP and adjusted FN each no higher than the strongest baseline. Otherwise stop. A pass cannot authorise deployment, establish a commercial case or prove safety.

Use the same 40 cases for comparison. Selecting the best of three on a small balanced set introduces selection effects. Differences of a few cases do not establish population accuracy or statistical significance.

## 5. Future local interface

The comparison path is dormant. For a comparison-capable study, pre-register one sealed offline `candidate.bundle` and its digest in the case file before approvals. Include weights, tokenizer, prompt, decoding settings, versioned loader specification and runtime details. A null digest makes the study rules-only. Do not add a candidate to an already scored set.

A future reviewed local loader implements `LocalAdapter` in [evaluate.py](evaluate.py). Calling `evaluate(private_folder, load=approved_loader)` reruns validation and baselines before it can call the loader. Supply a pathlib Path and one trusted loader. The loader receives only the verified bundle path and returns a callable that consumes one message at a time with no context carried across cases. No implementation is supplied. Disable sampling, pin seeds and threads, and enforce a pre-agreed per-message timeout in the future adapter. Timeouts must raise an exception and count as invalid. Abort an incomplete run without reporting partial results.

The runner exclusively creates `model.attempt` before loading. A failed launch consumes the attempt. Preserve the marker even on failure. One private custodian must control the single frozen directory and prevent copies, deletion or alternative loaders. Local files cannot enforce this across machines.

Elapsed times use a monotonic performance counter around each call. Report median and summed nanoseconds across all calls including exceptions. Peak bytes use Python tracemalloc during the loop, including harness overhead. Null means tracing was already active. Tracing affects latency. File reading, loading and digest checks are excluded. Native allocations, resident model weights, accelerator memory and cold start need separate measurement before any device decision. No resource target has been validated.
