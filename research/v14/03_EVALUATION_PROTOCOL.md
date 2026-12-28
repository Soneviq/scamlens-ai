# 03 · Private custodian protocol / Ιδιωτικό πρωτόκολλο

**Pending human evidence.** The kit contains blank UTF-8 forms. No approvals or independent cases are supplied. Work offline on Linux x86-64 with Python 3.11+ and libseccomp.so.2. Use a disconnected single-user account, a trusted installation, private encrypted storage and no synchronisation. Never work in Git or a served directory. Keep an independent custody log. No identity, signature, consent or personal message belongs in the kit.

## English role cards

**Author only.** An independent Greek writer fills cases.json with 40 original fictional Greek messages, one per neutral ID m01–m40. Aim for 20 current payment requests and 20 controls. Mix in random order without encoding labels. Balance delivery, reservations, refunds, cancellations, payment reminders, negative instructions, quotations, ambiguous wording and unrelated fees. Include amounts on both sides. Avoid near copies, participant material and any development or translated prototype example. No actual links, identifiers or contact details. Use a private pseudonymous author code. Set fictional to true only after checking. Return only cases.json privately.

**Reviewer card — distribute this paragraph alone with the blinded materials.** Work alone. Assign payment if the message currently asks the recipient to send money, even indirectly or to release a refund. Any active demand takes precedence. Use control for a receipt, cancellation, refund notice, negated instruction, quotation alone or unrelated fee without an active demand. This says nothing about fraud. Flag unresolved ambiguity privately and leave the label blank pending clarification. Do not guess, consult another reviewer, use AI, or seek a target balance. Copy cases_sha256 from blind.json, enter your assigned code and label each ID in the first form. Return it privately. Only after reconciliation, independently complete the final form with the same code and digest. Set approved to true only if you personally endorse every final label.

## Ελληνικές οδηγίες

**Μόνο για τον συντάκτη.** Ανεξάρτητος συντάκτης συμπληρώνει το cases.json με 40 πρωτότυπα, φανταστικά ελληνικά μηνύματα, ένα ανά κωδικό m01–m40. Στόχος είναι 20 ενεργά αιτήματα πληρωμής και 20 μηνύματα ελέγχου σε τυχαία σειρά χωρίς ενδείξεις κατηγορίας. Κάλυψε παραδόσεις, κρατήσεις, επιστροφές, ακυρώσεις, υπενθυμίσεις πληρωμής, αρνήσεις, παραθέματα, αμφίσημες διατυπώσεις και άσχετες χρεώσεις. Χρησιμοποίησε ποσά και στις δύο ομάδες. Απόφυγε παραλλαγές, υλικό συμμετεχόντων, παραδείγματα ανάπτυξης, μεταφράσεις του πρωτοτύπου και πραγματικά στοιχεία. Συμπλήρωσε τον ιδιωτικό κωδικό σου και όρισε fictional σε true μόνο μετά τον έλεγχο. Επίστρεψε ιδιωτικά μόνο το cases.json.

**Κάρτα αξιολογητή — κοινοποίησε μόνο αυτή την παράγραφο με το τυφλό υλικό.** Εργάσου ανεξάρτητα. Επίλεξε payment όταν ζητείται τώρα αποστολή χρημάτων, ακόμη και έμμεσα ή για την αποδέσμευση επιστροφής. Ένα ενεργό αίτημα υπερισχύει. Επίλεξε control για απόδειξη, ακύρωση, ενημέρωση επιστροφής, απαγόρευση πληρωμής, απλή παράθεση ή άσχετη χρέωση χωρίς ενεργό αίτημα. Η ετικέτα δεν κρίνει αν υπάρχει απάτη. Αν υπάρχει ανεπίλυτη ασάφεια, άφησε κενό και ενημέρωσε ιδιωτικά τον υπεύθυνο. Μην μαντέψεις, μη συμβουλευτείς άλλο άτομο ή AI και μην επιδιώξεις συγκεκριμένη αναλογία. Αντέγραψε το cases_sha256 από το blind.json, πρόσθεσε τον κωδικό σου και συμπλήρωσε την πρώτη φόρμα ανά ID. Επίστρεψέ την ιδιωτικά. Μετά την επίλυση διαφορών συμπλήρωσε ανεξάρτητα την τελική φόρμα με τον ίδιο κωδικό και αποτύπωμα. Όρισε approved σε true μόνο αν εγκρίνεις προσωπικά όλες τις ετικέτες.

## Custodian sequence

From the extracted kit root use the following commands. Use the same frozen host throughout. The blank forms in templates are for inspection. Init creates fresh owner-only files at a new path outside the kit.

```sh
PRIVATE="$HOME/private-study-v14"
python3 -B research/v14/study.py init "$PRIVATE"
# After authoring and candidate selection
python3 -B research/v14/study.py blind "$PRIVATE"
# After both separate first passes
python3 -B research/v14/study.py conflicts "$PRIVATE"
# After resolution, final independent approvals and settings
python3 -B research/v14/study.py validate "$PRIVATE"
python3 -B research/v14/study.py freeze "$PRIVATE"
# Enter the separately archived freeze digest
read -r PIN
python3 -B research/v14/study.py run "$PRIVATE" "$PIN"
python3 -B research/v14/study.py check "$PRIVATE" "$PIN"
```

1. Assign three different private codes of 1–48 lowercase ASCII letters, digits, underscores or hyphens. Check real independence separately. Limit messages to 2,000 characters. Select the comparison plan **before blinding**. For rules only leave candidate_sha256 and model_revision null and set stage2_hours to zero. This precludes adding a model later. Otherwise verify official provenance, store candidate.bundle privately and record its SHA-256 and exact 40-character lowercase upstream commit. Follow document 07. No model selection after seeing results.
2. Give each reviewer only blind.json, their blank first-N.json and the reviewer card in one language. Keep code, balance, author's identity, other labels and predictions hidden. Preserve both originals separately. Require all labels. If ambiguity prevents labelling, halt before scoring. The blind file contains only IDs, text and case digest.
3. Discuss disputed IDs against the definition without showing outputs. Record reasons privately. Create resolution.json only for disagreements, mapping every disputed ID to live-request or no-live-request. Send each reviewer only their own review-N.json and agreed rationale for separate confirmation. Unchanged first-pass items must match. Stop on unresolved disagreement or incorrect balance. Never rebalance labels to pass validation.
4. In settings.json enter the allocated stage1_hours, stage2_hours and working_days. Confirm each safeguard only on genuine evidence. Keep actual labour, elapsed days, incidents and hardware records separately. Stop immediately on overrun, isolation failure, unexpected disclosure or safety incident. Withhold all results if post-run checks fail.
5. Freeze once, store the printed digest with the custodian outside the directory, run once and compare the receipt digest with the separately archived original on every check. Never reset a marker or edit frozen inputs. Changes require a fresh independently reviewed study. Check replays scoring from private records without running predictions again. Only consider results.json, results.csv and report.md for disclosure following reconciliation and human clearance. All other material stays private.

**Επίλυση διαφωνιών.** Ο υπεύθυνος διατηρεί τις αρχικές κρίσεις χωριστά και κοινοποιεί μόνο τους αμφισβητούμενους κωδικούς για επανεξέταση βάσει του ορισμού. Καταγράφει ιδιωτικά την αιτιολογία και ζητά χωριστή τελική έγκριση. Αν παραμένει διαφωνία ή δεν τηρείται η αναλογία, η διαδικασία σταματά. Απαγορεύεται η προσαρμογή ετικετών για ευνοϊκό αποτέλεσμα.
