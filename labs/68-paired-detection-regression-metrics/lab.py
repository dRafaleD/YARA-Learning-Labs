def compare(labels, old, new):
    if set(labels) != set(old) or set(labels) != set(new):
        raise ValueError("sample IDs must match")
    if any(type(x) is not bool for group in (labels,old,new) for x in group.values()):
        raise ValueError("boolean labels required")
    result = {"improved": [], "regressed": [], "unchanged": []}
    for sample in sorted(labels):
        before, after = old[sample] == labels[sample], new[sample] == labels[sample]
        key = "improved" if after and not before else "regressed" if before and not after else "unchanged"
        result[key].append(sample)
    return result
