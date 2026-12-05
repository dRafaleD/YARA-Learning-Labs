# Lab 72 — Paired Recall and Scan Error Coverage

## Why the denominator matters

A YARA scan error is not a clean no-match result. When comparing old and new rule versions, use the same positive samples for which both runs returned a usable result. Retain excluded sample identities and report the coverage of the paired cohort. This measures conditional recall, not recall of the entire corpus; exclusions may bias the estimate.

| Positive sample | Old | New | Pair status |
|---|---|---|---|
| a | match | no_match | loss |
| b | error | match | excluded |
| c | no_match | match | gain |

Both paired recall values equal 1/2, delta = 0, one gain and one loss, and paired coverage = 2/3. A zero delta does not mean unchanged detections. If all pairs are excluded, recall and delta are undefined rather than zero.

## Run

```sh
python lab.py
python -m unittest -v test_lab.py
```

The [exercise](lab.py) uses exact fractions and the [tests](test_lab.py) check errors, empty denominators, duplicate sample identities and gains/losses.

## Practice

1. Replace the error in b with no_match. Answer: coverage becomes 1, old recall 1/3, new recall 2/3, delta +1/3.
2. Make every new status error; explain why coverage is 0 and delta undefined.
3. Describe why a scan timeout concentrated in one file family could bias the paired recall estimate.
4. Extend the comparison with a separate paired false-positive rate over negative labels.

This lab models recorded scan outcomes on synthetic inputs; it does not execute a YARA engine or benchmark live malware. A real evaluation should also pin rule versions, sample hashes, scan limits and engine versions.
