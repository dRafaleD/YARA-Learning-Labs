# Day 67 — Recall Confidence and Small Corpora

## Concept

Equal recall point estimates can have different uncertainty. Wilson score intervals assume independent Bernoulli observations; duplicate samples and biased corpora undermine interpretation. No positive labels means undefined recall.

## Worked example

2/2 and 200/200 recall=1; 95% Wilson lower bounds are approximately 0.34 and 0.98.

## Run locally

```sh
python evaluate.py
python -m unittest -v test_lab.py
```

Inspect [implementation](evaluate.py) and [regression tests](test_lab.py). Predict the negative and boundary outcomes before running.

## Mini challenge

Compare 8/10 and 80/100 and discuss why sample dependence matters.

## Evidence limits

Use only the supplied synthetic data. Document assumptions and unknown outcomes; this is not a production control.
