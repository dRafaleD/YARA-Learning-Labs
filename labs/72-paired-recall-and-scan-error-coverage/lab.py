from fractions import Fraction

STATUSES = {"match", "no_match", "error"}


def compare(rows):
    """Rows are (unique sample id, positive label, old status, new status)."""
    seen = set()
    total = eligible = old_hits = new_hits = gains = losses = 0
    excluded = []
    for sample, positive, old, new in rows:
        if (not isinstance(sample, str) or not sample or sample in seen
                or type(positive) is not bool or old not in STATUSES or new not in STATUSES):
            raise ValueError("invalid or duplicate sample")
        seen.add(sample)
        if not positive:
            continue
        total += 1
        if "error" in (old, new):
            excluded.append(sample)
            continue
        eligible += 1
        old_hits += old == "match"
        new_hits += new == "match"
        gains += old == "no_match" and new == "match"
        losses += old == "match" and new == "no_match"
    return {"positive_total": total, "paired_positive": eligible,
            "excluded_positive": excluded, "gains": gains, "losses": losses,
            "old_recall": Fraction(old_hits, eligible) if eligible else None,
            "new_recall": Fraction(new_hits, eligible) if eligible else None,
            "delta": Fraction(new_hits-old_hits, eligible) if eligible else None,
            "coverage": Fraction(eligible, total) if total else None}


if __name__ == "__main__":
    print(compare([("a", True, "match", "no_match"),
                   ("b", True, "error", "match"),
                   ("c", True, "no_match", "match")]))
