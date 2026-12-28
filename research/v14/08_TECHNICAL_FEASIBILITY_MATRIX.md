# 08 · Technical feasibility and competing alternatives

| Capability | Evidence | Status | What would change the decision |
| --- | --- | --- | --- |
| Bilingual verification walkthrough | P7-06 | Working simulation | Separately approved evidence of comprehension and independent checking |
| Offline rules, review gates and scoring | P7-01–03 | Engineering checks passed | Genuine independent labels and reconciled run |
| Offline model execution | P7-04–05 | Conditional adapter only | Trusted weights, frozen host, fit and error reduction |
| Defensible market advantage | P7-07 | Unproven | Comparative user outcomes, competitor verification and economic evidence |

## Competitive hypothesis

Official public source review on 2026-12-28. These are source-level observations, not installations or claims about every product version. A question mark means the source did not establish the capability. Greek user interface text does not establish Greek semantic detection.

| Criterion | ScamLens v13/v14 | SpamBlocker | Thunderbird | Signal Android |
| --- | --- | --- | --- | --- |
| User selects a message | Fixed examples only | SMS notification filtering | Link interaction | Safety tips for message requests |
| Local private processing | Local rules, conditional worker | Offline features and local SMS training documented, optional network features | ? | Static guidance only assessed |
| Contextual payment recognition | Rules under test | Regex and local training, payment specificity unknown | Link mismatch focus | Money and courier warnings |
| Independent verification before paying | Scripted channel-specific step | ? | Destination comparison | Identity caution |
| Explicit uncertainty | Fee and sender unresolved | ? | Explains link discrepancy and tracking possibility | Name unverified notice |
| Action-first guidance | One check per example | Blocking controls | Link choices | Ignore unfamiliar requests, avoid links |
| Avoid misleading verdicts | No safety verdict in experiment | Block/allow is a filter decision | Qualified warning plus stronger confirmation copy | Qualified money warning |
| Greek contextual support | Greek examples, unvalidated rules | ? | ? | Greek safety tips verified |

Sources and reproduction anchors:

- [SpamBlocker project documentation](https://github.com/aj3423/SpamBlocker/blob/master/README.md) — SMS, Local AI Training, Regex, READ_SMS and Privacy.
- [Thunderbird source strings](https://github.com/mozilla/releases-comm-central/blob/master/mail/locales/en-US/chrome/messenger/messenger.properties) — phishingBarMessage and confirmPhishingUrlAlternate.
- Signal's [English](https://github.com/signalapp/Signal-Android/blob/main/app/src/main/res/values/strings.xml) and [Greek](https://github.com/signalapp/Signal-Android/blob/main/app/src/main/res/values-el/strings.xml) strings — SafetyTips_detail_tip1 through tip5.

Google Messages support and Bitdefender Scamio pages returned HTTP 403 here. Exclude them from scored claims and revisit before any positioning decision. This selection is limited to accessible primary sources and includes adjacent consumer protections.

**Inference.** SpamBlocker is the strongest technical comparator in this sample because local SMS training and configurable rules already address privacy and detection. Signal illustrates why Greek warnings alone are weak differentiation. The strongest low-cost substitute is an existing filter plus an independent check in the original app. A promising narrow hypothesis is that separating the expected event from an unverified fee and naming one trusted channel helps users act appropriately. Test against that substitute and a static Greek checklist. Measure appropriate verification choices, missed requests, unnecessary interruptions, time and disclosure burden under a separately approved study. The proposed 40 cases cannot establish those behavioural outcomes, defensibility, uniqueness or demand.
