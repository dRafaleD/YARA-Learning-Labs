# Day 69 — Paired Regression Error Categories

## Concept

Compare paired synthetic detection outcomes and split changes into repaired false negatives, repaired false positives, new false negatives and new false positives. Equal aggregate accuracy can mask changes in error type. The six groups partition the labeled corpus; the result depends on label quality and does not execute YARA.

## Worked example

Positive a changes from false to true: fixed_fn. Negative b changes from false to true: new_fp. Accuracy is unchanged but the error profile shifts.

## Local practice

Read the [implementation](lab.py) and predict the result.

```sh
python -m unittest -v test_lab.py
```

Change a boundary case in the [tests](test_lab.py) and record the result.

## Mini challenge

Use six harmless text samples and manually labeled outcomes. Build a before/after confusion matrix and explain which error categories matter for a defensive release decision.

## Review

- Which assumptions are required?
- Which inputs are rejected?
- What does this result not prove?

Use synthetic local examples only.

[Türkçe](notes.tr.md)
