# 06 · Reproducible engineering checks

Run from the repository root with Python 3.12.14 on Linux. Set AXE_JS to the absolute path of a local axe-core 4.14.1 axe.min.js. Browser QA uses Chromium 156 and Playwright 1.62.0. Use a disconnected trusted machine. The browser test uses loopback only.

```sh
# A
git diff --exit-code 77028b4e84a5313b364b3cce72d7c6f25ec7c69a -- README.md .nojekyll index.html privacy.html assets
# B
(cd research/v13 && python3 -B -m unittest -v)
# C
(cd research/v14 && python3 -B -Werror -m unittest -v)
# D
python3 -B research/v13/qa_browser.py "$AXE_JS"
# E
python3 -IB research/v14/offline.py probe
# F, with the trusted CPU runtime installed
python3 -IB research/v14/offline.py runtime
```

Observed outputs on 2026-12-28:

| Check | Result |
| --- | --- |
| A | Exit 0, no differences |
| B | Ran 17 tests, OK |
| C | Ran 19 tests, OK, including timeout, cancellation, score tamper, replay, invalid responses and mocked backend contracts |
| D | Original links, 36 walkthroughs and reset OK. 320, 375, 390, 768, 1024, 1366, 1440, 1920 and 2560 OK. 54 experimental walkthroughs, 4 axe scans, keyboard, storage, requests and console OK |
| E | Exit 0. Network namespace creation separately returned operation not permitted |
| F | Base interpreter lacked llama_cpp. With GCC/G++ and llama-cpp-python 0.3.16 built in an external virtual environment, isolated runtime import exited 0. The label grammar also parsed successfully |

The fixture export test bypasses human intake explicitly and uses temporary structural tokens. It exercises only software plumbing. No scores from fixtures are study results. A cancellation test initially exposed unclosed pipes. The worker now closes them and the warning-strict suite passed. Validation of blank forms is expected to fail. The release kit contains no approvals. No trained inference, independent run, manual assistive technology audit or production change occurred.

For runtime reproduction prepare a separate trusted build environment with a verified distribution of llama-cpp-python 0.3.16, GCC/G++, CMake and dependencies. This run set CC=gcc, CXX=g++ and CMAKE_ARGS="-DGGML_NATIVE=OFF -DGGML_OPENMP=OFF -DGGML_CCACHE=OFF". Transfer a reviewed offline runtime to the study host before handling any study data. Run all CLI steps under that same interpreter.
