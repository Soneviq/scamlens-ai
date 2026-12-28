# ScamLens AI · Technical feasibility v13

**Executive recommendation under consideration — Invest Narrowly.** Fund one bounded test of Greek payment-request detection and independent verification guidance. Defer a general scam classifier, model integration in the participant site, real-message handling and commercial rollout. No comparative result is available.

This is a technical supplement. The original [research plan](../../README.md), six neutral scenarios and participant walkthrough remain unchanged. No participant recruitment, survey, additional collection or change to the locked research protocol is proposed here.

## What the evidence supports

| Evidence class | Interpretation |
| --- | --- |
| Observed in engineering QA | A standalone page displays fixed Greek and English guidance offline over loopback. Three deterministic approaches run in Python. Software tests exercise the proposed decision logic. See [QA record](QA.md). |
| Inference | A small rules-first experiment can test whether adding a model is worth further investigation. Starting with rules avoids buying model infrastructure before measuring the remaining errors. |
| Assumptions | A payment request can be defined consistently in Greek. An independent channel exists for the user. Reviewers can create meaningful controls. See the register below. |
| Proposed experiment | Freeze the protocol and independently review 20 fictional Greek requests and 20 controls. Apply the [decision rules](EVALUATION.md) once. A model comparison is conditional. |
| Unknown | Performance on independent messages, willingness to act, actual harm reduction, operating costs, product demand and commercial viability. |

## Separate walkthrough

From the repository root, run `python3 -m http.server 3000 --bind 127.0.0.1` in a trusted local checkout. Open `http://127.0.0.1:3000/research/v13/`. Stop with Ctrl+C. Keep evaluation materials outside the served tree. There is no navigation to this page from the participant site.

Switch between EN and ΕΛ. Choose delivery, booking or refund and reveal one verification step. For example, expecting a parcel explains why the message feels plausible. It does not confirm a release fee. The proposed response is to check the original order in the shop's own app. No example determines legitimacy. All text is authored in advance and the browser has no connection to the scoring code.

## Architecture and data flow

```mermaid
flowchart TD
    O[Original participant site] --> P[Existing walkthrough unchanged]
    A[Local HTML, CSS, JS and fictional examples] --> B[Experiment in browser memory]
    B --> C[Expected event, unresolved charge, one check]
    D[Development examples] --> E[Rule tests and overlap exclusion]
    F[Private fictional Greek case set] --> H{Review and validation}
    G[Two private label files] --> H
    E --> H
    H -->|missing or conflicting| X[Block before scoring]
    H -->|approved| I[Three local rules on identical messages]
    I --> J{Best total errors}
    J -->|0 to 2| K[Stop]
    J -->|3 or more| L[Permit one frozen offline candidate]
    L -. future adapter .-> M[Compare on the same cases]
    I --> N[Aggregate counts and resource measurements]
    M --> N
```

The Python runner gives each predictor one string per call. Labels stay with the scorer. Browser selections never enter the runner. The local adapter is an interface only. No weights, inference engine, API key, paid service or remote processing is needed for the delivered workflow.

## Assumption register

| ID | Assumption | Check and consequence if unsupported |
| --- | --- | --- |
| A1 | Reviewers can separate a current payment request from discussion of money. | Require independent first passes and resolve every disagreement before execution. Stop if intent cannot be resolved. |
| A2 | Controls exercise the same topics and vocabulary as requests. | Review matched topics, amounts, quotation styles and cancelled events before freezing. Reject obvious label cues or reused templates. |
| A3 | The suggested official channel is accessible. | A separately approved usability study would need to test comprehension and availability. Avoid claims of behaviour change. |
| A4 | One local model could improve on rules within device constraints. | Only consider it past the error gate. Predefine target hardware, time and memory limits before any inference. Infeasibility ends this line of investment. |
| A5 | The small balanced set can screen for a reason to do further work. | Report raw counts and uncertainty. Require a larger, separately authorised validation before generalising. |

## Privacy, security and limitations

- The experiment accepts fixed choices only. It has no text fields, uploads, telemetry, cookies, external fonts or persistent state. Its page policy blocks connections and form submission. Local static hosting can still produce ordinary request logs. No message goes into a URL.
- Use only newly authored fiction. Keep reviewer codes, labels, cases, reports, model files and approvals on a private offline machine away from Git, web roots and synced folders. Restrict access to the evaluator and use an agreed disposal schedule. No private evidence belongs in a PR. The runner writes only a digest marker for an attempted candidate.
- Validate the provenance of any future runtime and bundle. Use a disconnected process, read-only artifacts, no tools, no logging or caches, no downloads and an external resource limit. A digest detects substitution relative to the freeze. It cannot certify code safety. The Python interface is not a sandbox.
- Short expressions cannot establish sender identity, actual debt or fraud. Ambiguous verb forms, quoted instructions, nested negation, unusual punctuation, transliteration, indirect requests and mixed languages can defeat rules. Translation quality and readability need independent human review.
- A public branch makes the code and fictional examples visible. The noindex directive is not access control. Pages serves the root of main. Keep the work unmerged and exclude research files from any future public build unless explicitly approved.

## Change log

**v13**, based on `77028b4`. Added a separate verification walkthrough, Greek Inter subset under the [existing font notice](../../assets/fonts/Inter-OFL.txt), development fixtures, three baselines, review and scoring controls, a future local adapter contract, tests and technical documentation. No production code, protocol or deployment setting changed.
