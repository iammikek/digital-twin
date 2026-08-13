# Exemplar: ADR — retrieval twin before fine-tune

## Context
The team wanted a “digital sibling” that could answer in a staff engineer’s style for platform questions.

## Options
1. Fine-tune a small model on chat logs first
2. Ship editable canon + retrieval first; fine-tune only if voice stays weak

## Decision
Ship canon + retrieval first.

## Why
- Facts and red lines must stay editable week to week
- Canon is portable across machines; opaque weights are not
- Wrong answers should fail as “missing from canon,” not confident fiction

## Consequences
- Answers must rest on retrieved passages
- “Not in canon” is a preferred failure mode
- Style fine-tunes are optional later, never a substitute for source material
