# ScamLens AI

**Think before you click.**

An independent AI Program Management MBA Capstone research project by Dionysis Karamitopoulos, Information Security & GRC Specialist and MBA Candidate.

![ScamLens AI prototype showing a fictional email and its warning signs](assets/images/og-image.png)

## Final Capstone recommendation

**INVEST NARROWLY.** Reserve at most **eight combined staff hours at an assumed €40 per hour, capped at €320**, to review one wording decision. When should a Greek delivery message prompt a question about verifying a fee? This is a planning estimate. No spending is confirmed.

The original research protocol favoured delay. The final recommendation makes a limited exception only if the product owner still faces that decision and two Greek readers are available within the cap. Otherwise, defer the review. The proposal excludes production development, a live pilot and deployment. AI assistance remains a product concept.

Allow two hours to prepare fictional Greek examples, two hours per reader for independent review and two hours to compare judgments. Retain a question for possible later testing only when both readers identify a payment request and agree the wording assumes no debt. Where they disagree, use only the general checklist. Remove wording that implies a debt or encourages payment. Stop at the cap and record unresolved cases.

## Research methodology (Capstone v17)

The study included 10 written interviews with follow-up questions, two Tally surveys and one five-person business-model discussion. The counts describe participation in each activity and may overlap.

A post in the Udacity MBA community and six private invitations produced no documented student research replies. A mentor supported using external participants and documenting this constraint. The planned student walkthrough did not take place. The two surveys do not establish two separate forms of student engagement.

- The first survey, shared on LinkedIn, received nine responses. Six respondents would consider only a free version.
- The second survey presented a fictional £1.49 delivery fee and a prewritten English tip. Both respondents kept their original choice and confidence rating. One still chose to open the link. One respondent found the tip confusing. One reported a prior interview. Neither identified as a Udacity MBA student.

These two responses suggest reviewing the clarity of the first instruction. They cannot establish safer behaviour, validate Greek wording or satisfy the original walkthrough threshold. The proposed spending cap remains unchanged. The public repository excludes individual responses, interview records and participant screenshots.

## Technical assessment and prototypes

The [D08 exercise and results](research/v16/README.md) cover 40 AI-assisted fictional English messages. Three deterministic rules illustrate the trade-off between missed requests and false alerts. The exercise provides no independent validation, participant findings, Greek accuracy estimate or trained AI result.

The public website summarises the research as of 30 December 2026. Its six original walkthrough scenarios are unchanged. The separate [English and Greek experiment](research/v13/index.html) illustrates independent verification and uncertainty with fixed examples. Neither prototype measures changes in behaviour.

## Product concept and demo

The proposed tool would examine a message, highlight suspicious requests, explain risk in plain language and suggest independent checks. The user makes the final decision. Real-world message analysis, privacy safeguards and future multilingual support would require technical evaluation.

The interactive walkthrough covers a bank SMS, delivery fee, security alert, shopping offer, appointment reminder and ambiguous request. Choose an example and an initial impression, then select **Reveal Analysis**. Each assessment explains the clues, their significance, a practical next step and remaining uncertainty. You can compare examples in any order or reset progress.

All examples are fictional. The scan is illustrative and the explanations are predefined. There is no live model, threat lookup, safety guarantee or production cybersecurity service. AI advice can be incorrect. Verify unexpected requests through an official channel you find independently.

## Architecture

Static HTML, CSS and vanilla JavaScript. No build, server-side application, external AI calls, database, account, API key, paid service or package installation is required.

| Path | Purpose |
| --- | --- |
| `index.html` | Prototype, research summary and researcher profile |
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

Open `http://127.0.0.1:3000/scamlens-ai/` in a modern browser. Use HTTP so module imports and external SVG symbols load correctly. The separate walkthrough is available at `/scamlens-ai/research/v13/` on the same local server. Stop the server with Ctrl+C.

### Verification checklist

1. Follow the header, mobile menu, footer and privacy links. Check keyboard focus, Escape and reduced motion.
2. Try each of the three answers on all six examples. The first four should show “Suspicious”, the reminder “No obvious warning signs” and the final example “Further verification needed”.
3. Check highlights, four explanations, progress, next example and reset, including cancellation during a scan.
4. Check for overflow at 320, 375, 390, 768, 1024, 1366, 1440, 1920 and 2560 CSS pixels.
5. Check browser developer tools for errors, missing assets, network requests during the demo and stored data.

© 2026 Dionysis Karamitopoulos. All rights reserved. The bundled Inter font is covered by its [own licence](assets/fonts/Inter-OFL.txt).
