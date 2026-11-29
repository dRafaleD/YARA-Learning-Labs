# Lab 66 — Per-Group Metric Support and Undefined Rates

## Learning objectives

Precision is undefined when there are no predicted positives; recall is undefined without positive labels. Report denominators alongside metrics and exclude undefined values from macro averages explicitly.

## Worked example

A group with TP=0, FP=0, FN=3 has undefined precision and zero recall; a group with no labels has undefined recall.

## Local exercise

Run the companion `evaluate.py` on the supplied synthetic cases. Predict each result first, then compare with the assertions. No network, credentials or real artifacts are needed.

## Review questions

1. What invariant must hold before returning a positive conclusion?
2. What happens at the boundary in the example?
3. Which conclusions remain unsupported by this model?

## Mini challenge

Add one empty-input case, one exact-boundary case and one conflicting-input case where applicable. Document the expected outcome before running it.

## Limits

This is a teaching model, not a production security control. Keep unknown results distinct from verified negatives.
