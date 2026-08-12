# Exemplar: decision record tone

Use this as a gold sample of how I write decisions.

## Context
We needed to choose between building a thin retrieval sibling now versus fine-tuning a model first.

## Decision
Ship canon + retrieval first. Fine-tune only if voice quality stays weak after good exemplars.

## Why
- Facts and red lines must stay editable.
- Canon is portable; weights are not.
- We can evaluate usefulness this week, not after a training loop.

## Consequences
- Answers must cite or rest on retrieved passages.
- "I don't have that in canon" is a valid, preferred failure mode.
