# Engineering QA record

The observations below concern software behaviour only. The independent Greek evaluation has not run. No model predictions, participant behaviour, interviews or commercial outcomes were measured.

## Reproduce

From the repository root, use a checkout with the base commit available. The framework requires only Python 3.11+ and its standard library. Browser QA additionally uses Python Playwright, Chromium and a local axe-core script. Tested with Python 3.12.14, Playwright 1.62.0, Chromium 156.0.8078.79 on Linux and axe-core 4.14.1. Supply the absolute file path of an already installed axe.min.js as AXE_JS. Do not run with Python assertions disabled.

```sh
git diff --exit-code 77028b4e84a5313b364b3cce72d7c6f25ec7c69a -- README.md .nojekyll index.html privacy.html assets
cd research/v13
python3 -B -m unittest -v
python3 -B qa_browser.py "$AXE_JS"
```

The browser script starts a temporary local server, prohibits external page requests and closes the server afterwards. It can use Chromium on PATH or the Playwright-managed browser. Run on a trusted machine with no private files in the checkout.

## Observed outputs

- The Git comparison returned zero with no output. It covers the root research description, walkthrough, all six original scenario records, styling and assets.
- Unit tests reported `Ran 11 tests` and `OK`. They cover development examples, feature differences, error accounting, timing and memory fields, tie resolution, thresholds, missing or conflicting approvals, class balance, duplicates, freeze mismatch and one-attempt enforcement. Numbered dummy strings, temporary file structures and count arithmetic exercise software branches only. No AI outputs are generated.
- With no reviewed files, `python3 -B evaluate.py .` exited 2 with `Blocked: missing or unreadable evaluation material`. No metrics were emitted.
- Browser QA completed the following checks.

```text
Original links, 36 walkthroughs and reset OK
320 OK
375 OK
390 OK
768 OK
1024 OK
1366 OK
1440 OK
1920 OK
2560 OK
54 walkthroughs, 4 axe scans, keyboard, storage, requests and console OK
```

The original checks exercise every answer for each of the six scenarios at 390 and 1440 px. The separate experiment checks three examples in two languages at all nine widths, with the verification step collapsed and expanded. Tests inspect horizontal bounds, adjacent controls, SVG rendering, keyboard toggling, cookies, web storage, network requests and browser errors. Axe checked the expanded delivery example in both languages at 320 and 1440 px. An initial label mismatch on the two language buttons was corrected before the passing run.

The prior local participant regression script was also rerun at the project subdirectory. It passed all nine widths, 32 internal link clicks per tested device layout, scan cancellation, keyboard operation and reload. The external repository destination was checked through GitHub separately. No public Pages deployment was tested or changed.

## Remaining checks

Automated checks cannot establish WCAG conformance. Manual screen reader review, native Greek copy review, physical devices, other browser engines and user comprehension remain open. No assessment of inference latency, memory on target devices or error rates from reviewed cases is available. The future local adapter and its operational isolation remain untested.

## Directional scoring regression check

Python 3.12.16, from research/v13, after the scoring revision:

- `python -B -m unittest -v` passed 17 tests. Six added tests cover unresolved controls, invalid payment predictions, an exact three-error gain, raw regressions hidden by adjusted counts, missing attribution and the two-error stop.
- `python -B evaluate.py .` exited with code 2 and no metrics when private material was absent.
- All new checks use constructed counters or dummy values. No independent dataset or model was evaluated. The browser results above are from the earlier run.
