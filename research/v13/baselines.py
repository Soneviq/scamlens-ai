"""Development rules for current requests to pay. No sender or fraud judgement."""
import re
import unicodedata

PAYMENT = "payment"
CONTROL = "control"
ABSTAIN = "abstain"


def normalise(text):
    folded = unicodedata.normalize("NFD", text.casefold())
    return "".join(c for c in folded if not unicodedata.combining(c))


# Greek casefold maps final sigma to σ. Use complete word matches.
MONEY = re.compile(
    r"[€£$]|\b(?:ευρω|eur|usd|gbp|πληρω[μσ]\w*|εξοφλη\w*|payment|χρεωσ\w*|οφειλ\w*|τελοσ|τελη|ποσο|"
    r"αντιτιμο|προκαταβολ\w*|χρημα\w*|δοσ[ηε]\w*|υπολοιπο|fee|pay|deposit|money|balance)\b"
)
DIRECT = r"πληρωσ(?:ε|τε|εισ|ετε)|εξοφλησ(?:ε|τε|εισ|ετε)|καταβαλ(?:ε|ετε|εισ|τε)|καταβαλλετε|pay"
TRANSFER = r"στειλ(?:ε|τε|εισ|ετε)|μεταφερ(?:ε|τε|εισ|ετε)|καταθεσ(?:ε|τε|εισ|ετε)|send|transfer"
VERB = re.compile(rf"\b(?:{DIRECT}|{TRANSFER})\b")
QUOTES = re.compile(r"""«[^»]*»|“[^”]*”|‘[^’]*’|"[^"]*"|(?<!\w)'[^']*'(?!\w)""")
BOUNDARY = re.compile(
    r"[?!;:\n·]|(?<!\d)[.,]|[.,](?!\d)|\b(?:αλλα|ομωσ|ενω|και|οποτε|but|and|however)\b"
)
NEGATED = re.compile(
    r"\b(?:μην?|δεν|δε|ουτε|χωρισ|ποτε|απαγορευεται|not|never|don['’]t|no need)\b"
    r"(?:\s+\w+){0,4}\s*$"
)
CLOSED = re.compile(
    r"\b(?:επιστροφ\w*|επιστραφ\w*|ακυρω\w*|ακυρ\w*|ολοκληρω\w*|"
    r"εληφθη|εγινε|εξοφληθηκε|πιστωθηκε|refund\w*|cancel\w*|received|completed)\b"
)
DUE = re.compile(
    r"\b(?:απαιτειται|απαιτουμενη|εκκρεμει|οφειλετε|οφειλεισ|απαιτουνται|"
    r"πρεπει να γινει|due|required)\b"
)


def keyword(text):
    return PAYMENT if MONEY.search(normalise(text)) else CONTROL


def verb(text):
    return PAYMENT if VERB.search(normalise(text)) else CONTROL


def contextual(text):
    text = QUOTES.sub(" ", normalise(text))
    if re.search(r'[«»“”"‘]|(?<!\w)\x27|\x27(?!\w)', text):
        return ABSTAIN
    for clause in BOUNDARY.split(text):
        # A fee demanded to obtain a refund is still a demand for payment.
        for match in VERB.finditer(clause):
            if NEGATED.search(clause[:match.start()]):
                continue
            if re.fullmatch(DIRECT, match.group()) or MONEY.search(clause[match.end():]):
                return PAYMENT
        if MONEY.search(clause) and not CLOSED.search(clause):
            for match in DUE.finditer(clause):
                if not NEGATED.search(clause[:match.start()]):
                    return PAYMENT
    return CONTROL


# Fixed tie priority, after errors, false negatives and false positives.
BASELINES = {"contextual": contextual, "verb": verb, "keyword": keyword}
