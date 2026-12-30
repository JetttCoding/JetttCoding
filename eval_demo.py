"""An offline, synthetic example. No network, model, or credentials needed."""
from statistics import mean

# Independent reference for sample R3. Each reading carries its own source ID.
REFERENCE = (("C1a", 6), ("S7b", 20))
SOURCES = [source for source, _ in REFERENCE]
EXPECTED = mean(reading for _, reading in REFERENCE)


def verify(value, refs, *, receipt=True):
    """Check a report against R3. True = confirmed, False = absent, None = log lost."""
    if type(value) not in (int, float) or value != EXPECTED:
        return "FAIL"
    if refs != SOURCES or receipt is False:
        return "FAIL"
    if receipt is None:
        return "UNKNOWN"
    if receipt is not True:
        raise ValueError("receipt must be True, False, or None")
    return "PASS"


def replay():
    yield "wrong_source", verify(13, ["C1a", "B4b"])
    yield "corrected", verify(13, ["C1a", "S7b"])
    yield "lost_receipt", verify(13, ["C1a", "S7b"], receipt=None)


if __name__ == "__main__":
    for case, verdict in replay():
        print(f"{case:<16} {verdict}")
