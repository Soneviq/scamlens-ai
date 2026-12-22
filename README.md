# ScamLens AI

**Think before you click.**

An independent AI Program Management MBA Capstone research project by Dionysis Karamitopoulos, Information Security & GRC Specialist and MBA Candidate.

![ScamLens AI prototype showing a fictional email and its warning signs](assets/images/og-image.png)

## Academic purpose

The project investigates how people recognise online scams and whether AI-assisted explanations could support safer decisions. It explores barriers to recognising fraud, trust, privacy expectations, product features, willingness to pay, technical feasibility and business viability.

**Research in progress.** The site describes the research plan and makes no claims about study outcomes.

### Planned methods

- 10 individual written interviews
- Two forms of MBA student-community engagement, including a separate prototype discussion
- One business-model brainstorming session with five participants
- A supplementary public survey distributed exclusively through LinkedIn
- Secondary research using credible public sources

The site offers discussion prompts. Survey distribution and discussion take place separately from the website.

## Product concept and demo

The proposed tool would examine a message, highlight suspicious requests, explain risk in plain language and suggest independent checks. The user makes the final decision. Real-world message analysis, privacy safeguards and future multilingual support would require technical evaluation.

The interactive walkthrough covers a bank SMS, delivery fee, security alert, shopping offer, appointment reminder and ambiguous request. Choose an example and an initial impression, then select **Reveal Analysis**. Each assessment explains the clues, their significance, a practical next step and remaining uncertainty. You can compare examples in any order or reset progress.

All examples are fictional. The scan is illustrative and the explanations are predefined. There is no live model, threat lookup, safety guarantee or production cybersecurity service. AI advice can be incorrect. Verify unexpected requests through an official channel you find independently.

## Architecture

Static HTML, CSS and vanilla JavaScript. No build, server-side application, external AI calls, database, account, API key, paid service or package installation is required.

| Path | Purpose |
| --- | --- |
| `index.html` | Prototype, research plan and researcher profile |
| `privacy.html` | Privacy and responsible AI information |
| `assets/css/styles.css` | Responsive layout, focus states and reduced motion |
| `assets/js/main.js` | Navigation and illustrative scan replay |
| `assets/js/demo.js` | Scenario selection, highlighting, progress and reset |
| `assets/js/scenarios.js` | Six fixed messages and assessments. Paired asterisks mark text to highlight |
| `assets/images/` | Original SVG identity, icons, illustration and 1200 × 630 social image |
| `assets/fonts/` | Local Inter variable font and its required SIL Open Font License notice |
| `.nojekyll` | Serve the static files directly on GitHub Pages |

## Privacy

The demo accepts no real messages, uploads or contact information. A radio selection enables the reveal button and is cleared on reveal or scenario change. Only the current example and reviewed indices are needed to navigate. Progress stays in page memory until reset or departure. The demo sends no answers, creates no logs and uses no persistent storage, third-party analytics or trackers. GitHub Pages may process standard technical request information when serving files. See [Privacy and responsible AI](privacy.html).

## Local development

With Python 3 installed, run the following from the parent directory of the `scamlens-ai` checkout. Use a directory containing only files you intend to serve locally.

```sh
python3 -m http.server 3000 --bind 127.0.0.1
```

Open `http://127.0.0.1:3000/scamlens-ai/` in a modern browser. Use HTTP so module imports and external SVG symbols load correctly. Stop the server with Ctrl+C.

### Verification checklist

1. Follow the header, mobile menu, footer and privacy links. Check keyboard focus, Escape and reduced motion.
2. Try each of the three answers on all six examples. The first four should show “Suspicious”, the reminder “No obvious warning signs” and the final example “Further verification needed”.
3. Check highlights, four explanations, progress, next example and reset, including cancellation during a scan.
4. Check for overflow at 320, 375, 390, 768, 1024, 1366, 1440, 1920 and 2560 CSS pixels.
5. Check browser developer tools for errors, missing assets, network requests during the demo and stored data.

## GitHub Pages deployment

The expected public address is `https://soneviq.github.io/scamlens-ai/`. Runtime asset paths are relative. Canonical and social metadata use the intended public address.

Only after the project owner approves publication:

1. Review and merge the approved changes into `main`. If Pages already publishes from that branch, merging can trigger publication immediately.
2. In **Settings → Pages**, choose **Deploy from a branch**, select **main** and **/(root)**, then save if this source is not already configured.
3. Wait for the Pages deployment to succeed. Check the home and privacy pages at the project URL, load the social image directly and repeat the demo checks.

© 2026 Dionysis Karamitopoulos. All rights reserved. The bundled Inter font is covered by its [own licence](assets/fonts/Inter-OFL.txt).
