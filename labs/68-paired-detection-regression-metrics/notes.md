# Day 68 — Paired Detection Regression Metrics

## Concept

Compare two rule versions on identical labeled synthetic sample IDs. Aggregate accuracy can hide offsetting improvements and regressions. Reject incomplete or mismatched datasets; this lab models rule outcomes, not live YARA execution.

## Worked example

a positive, b negative; old misses a, new detects both. a improves, b regresses, accuracy remains 50%.

## Local practice

1. Read [the implementation](lab.py); predict the example's outcome.
2. In this directory run:

```sh
python -m unittest -v test_lab.py
```

3. Review [the regression tests](test_lab.py) and identify each boundary condition.
4. Change one synthetic input and record expected versus observed results.

## Mini challenge

Separate false-negative and false-positive regressions and report counts for each.

## Review

- Which assumptions are needed for the result?
- Which boundary case changes the decision?
- What does this model not establish about a real system?

Use synthetic local data only; no external service is required.

[🇹🇷 Türkçe](notes.tr.md)
