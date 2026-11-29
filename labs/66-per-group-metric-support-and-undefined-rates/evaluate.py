def rates(tp, fp, fn):
    if any(type(x) is not int or x < 0 for x in (tp, fp, fn)):
        raise ValueError("counts must be nonnegative integers")
    return {"precision": tp / (tp + fp) if tp + fp else None,
            "recall": tp / (tp + fn) if tp + fn else None,
            "predicted_positive": tp + fp, "actual_positive": tp + fn}

def macro(groups, metric):
    values = [g[metric] for g in groups if g[metric] is not None]
    return {"mean": sum(values) / len(values) if values else None,
            "defined_groups": len(values), "total_groups": len(groups)}

if __name__ == "__main__":
    a, b, c = rates(0, 0, 3), rates(2, 0, 0), rates(0, 1, 0)
    assert a["precision"] is None and a["recall"] == 0
    assert b["precision"] == 1 and b["recall"] == 1
    assert c["recall"] is None
    assert macro([a, b, c], "recall") == {"mean": .5, "defined_groups": 2, "total_groups": 3}
    assert macro([], "precision")["mean"] is None
    print("5 cases passed")
