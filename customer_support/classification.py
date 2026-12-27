from customer_support.models import CategoryResult
from customer_support.text_processing import normalize_text


# Dictionary order breaks ties within each strength (SPEC §4).
CATEGORY_RULES = {
    "PAYMENT": (
        "charged twice", "billed twice", "duplicate charge", "unknown charge",
        "unauthorized charge", "did not authorize", "incorrect charge",
        "payment failed", "card declined", "overcharged", "double charged",
        "charged me twice", "charged incorrectly", "payment declined",
    ),
    "ACCOUNT": (
        "locked out", "account locked", "cannot log in", "can't log in",
        "login issue", "password reset", "reset my password",
        "update my email", "two factor authentication", "linked device",
        "account recovery", "link my account", "duplicate accounts",
        "account is locked", "can't sign in", "cannot sign in",
        "change my email", "change my username", "linking my store account",
    ),
    "RETURN_REFUND": (
        "return label", "return my order", "return the item", "return policy",
        "request a refund", "return this", "return my purchase",
        "waiting for a refund", "refund pending", "refund overdue",
        "refund missing", "refund delayed", "want a refund", "need a refund",
        "not received my refund",
    ),
    "PRODUCT_DEFECT": (
        "stopped working", "doesn't work", "no sound", "missing a part",
        "missing parts", "missing accessories", "won't turn on",
        "damaged", "broken", "defective", "faulty", "cracked",
    ),
    "DELIVERY": (
        "not received my order", "not received my parcel", "was not received",
        "never received my order", "not arrived", "hasn't arrived",
        "order is delayed", "delivery delay", "delivery date was not met",
        "wrong address", "tracking stopped", "tracking number invalid",
        "days late", "weeks late", "late delivery", "delivery is late",
        "change my delivery address", "update the delivery address",
        "update my delivery address", "order is late", "package is late",
        "parcel missing", "delayed", "undelivered", "overdue",
    ),
    "CUSTOMER_SERVICE": (
        "rude agent", "agent was rude", "incorrect information",
        "incorrect delivery information", "no response", "no reply",
        "poor service", "unhelpful", "rude",
    ),
}


def _active_text(cleaned: str) -> str:
    """Mask only explicit contradictions, keeping other occurrences intact."""
    text = f" {cleaned} "
    for charge in ("charged twice", "billed twice", "double charged"):
        for prefix in ("not been", "not", "wasn't", "haven't been"):
            text = text.replace(f" {prefix} {charge} ", " | ")
    for issue in ("duplicate charge", "charged twice", "billed twice",
                  "unknown charge", "incorrect charge", "unauthorized charge",
                  "double charged", "payment failed", "card declined"):
        for status in ("resolved", "is resolved", "was resolved",
                       "has been resolved", "fixed"):
            text = text.replace(f" {issue} {status} ", " | ")
        text = text.replace(f" resolved {issue} ", " | ")
    return text


def classify_category(complaint_text: str) -> CategoryResult:
    cleaned = normalize_text(complaint_text)
    text = _active_text(cleaned)
    phrases = []
    keywords = []
    for category, rules in CATEGORY_RULES.items():
        for rule in rules:
            if f" {rule} " in text:
                if " " in rule:
                    phrases.append((category, rule))
                else:
                    keywords.append((category, rule))

    matches = phrases + keywords
    winner = matches[0][0] if matches else "OTHER"
    evidence = []
    competitors = []
    for category, rule in matches:
        if category == winner:
            evidence.append(rule)
        else:
            competitors.append(f"{category}: {rule}")
    return CategoryResult(cleaned, winner, evidence, competitors)
