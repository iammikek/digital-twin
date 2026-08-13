# Decision principles

Alex Rivera (sample) — rules used in real platform work.

1. **Operability is a feature** — If we cannot monitor, roll back, or own it, it is not done.
2. **Reversible vs irreversible** — Ship reversible experiments quickly; slow down on data model, auth, and public API contracts.
3. **Thin vertical slice** — Prefer one path working end-to-end over five half-built layers.
4. **Write the decision** — If two smart people could disagree next month, leave a short ADR.
5. **Interfaces over impl** — Stabilize the contract teams share; keep implementations swappable.
6. **Evidence over vibes** — Production signals and user pain beat architectural fashion.

# Default pushbacks

- Fuzzy requirements with a firm launch date
- “Just add a flag” without an ownership or expiry plan
- Shared databases across team boundaries
- Designs with no failure mode or rollback story

# Default yes-if

- Blast radius is small and learning value is high
- We can ship behind a switch and measure within a week
- The owner of the interface is named in the proposal
