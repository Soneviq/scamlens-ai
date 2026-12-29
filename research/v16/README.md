# D08 · Recognising payment requests

Run the following command from the repository root with Python 3.9 or later. It uses only the standard library.

```sh
python3 -B research/v16/reproduce.py
```

The [40 fictional English messages](D08_English_cases.csv) form 20 pairs. Each pair contains a payment request and a control. The authors prepared the examples with AI assistance and knowledge of the rules, assigned the intended labels before scoring and did not obtain independent review. This diagnostic exercise provides no independent validation, participant evidence, Greek-language accuracy estimate or AI performance result.

[The script](reproduce.py) passes only message text to the [unchanged rules](../v13/baselines.py). It scores predictions against the intended labels and checks all 120 predictions against the recorded columns. A missed request and a false alert each count as one error. The labels describe payment requests, not fraud.

| Rule | Missed requests out of 20 | False alerts out of 20 | Errors out of 40 |
| --- | ---: | ---: | ---: |
| Keyword | 2 | 16 | 18 |
| Verb | 8 | 9 | 17 |
| Contextual | 5 | 3 | 8 |

The contextual rule produced 13 fewer false alerts than the keyword rule but missed three more requests. In case 13b, it mistook a request to send a receipt for a request to pay. A question about a fee could therefore suggest a debt where none was stated.

Equal weighting matters. If a miss cost five times as much as a false alert, the keyword rule would incur 26 penalty points and the contextual rule 28. This illustrative weighting has no participant-derived basis. D08 informs the [wording review](../../README.md) without establishing that any rule improves decisions.
