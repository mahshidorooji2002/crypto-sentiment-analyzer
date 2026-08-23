"""Lightweight rule-based sentiment scorer for crypto text."""

POSITIVE = {
    "bullish", "surge", "rally", "breakout", "ath", "adoption", "partnership",
    "upgrade", "launch", "gain", "soar", "moon", "accumulate", "buy",
}
NEGATIVE = {
    "bearish", "crash", "dump", "hack", "exploit", "ban", "sec", "lawsuit",
    "delist", "scam", "rug", "fear", "sell", "liquidation", "drop",
}


def score_text(text: str) -> dict:
    tokens = set(text.lower().split())
    pos = len(tokens & POSITIVE)
    neg = len(tokens & NEGATIVE)
    total = pos + neg
    if total == 0:
        compound = 0.0
    else:
        compound = (pos - neg) / total
    label = "neutral"
    if compound > 0.2:
        label = "positive"
    elif compound < -0.2:
        label = "negative"
    return {
        "compound": round(compound, 3),
        "positive_hits": pos,
        "negative_hits": neg,
        "label": label,
    }


def analyze_batch(texts: list[str]) -> dict:
    scores = [score_text(t) for t in texts]
    avg = sum(s["compound"] for s in scores) / len(scores) if scores else 0
    return {
        "average_compound": round(avg, 3),
        "count": len(scores),
        "details": scores,
    }
