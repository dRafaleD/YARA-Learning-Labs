def classify(labels, before, after):
    """Compare aligned Boolean rule outcomes; no live scanning."""
    if set(labels) != set(before) or set(labels) != set(after):
        raise ValueError("sample IDs differ")
    if any(type(v) is not bool for group in (labels,before,after) for v in group.values()):
        raise ValueError("Boolean labels and outcomes required")
    result = {key: [] for key in (
        "fixed_fn", "fixed_fp", "new_fn", "new_fp", "unchanged_correct", "unchanged_wrong")}
    for sample in sorted(labels):
        truth, old, new = labels[sample], before[sample], after[sample]
        if old == new:
            key = "unchanged_correct" if old == truth else "unchanged_wrong"
        elif new == truth:
            key = "fixed_fn" if truth else "fixed_fp"
        else:
            key = "new_fn" if truth else "new_fp"
        result[key].append(sample)
    return result
