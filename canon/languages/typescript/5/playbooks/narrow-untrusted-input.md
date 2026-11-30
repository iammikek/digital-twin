# Playbook: typing untrusted input

1. Type the raw value as `unknown` at the boundary (`JSON.parse`, `response.json()`, `process.env` reads, message payloads).
2. Write one validator that turns `unknown` into the domain type. A type guard (`function isOrder(x: unknown): x is Order`) or a schema library both work; pick one per project and stay consistent.
3. Return a result type from the validator, not a thrown error for expected bad input, so callers must handle the failure branch.
4. Keep the validated type at the edges of the program. Inside the core, do not re-validate.
5. Test the validator with bad inputs: missing fields, wrong types, extra fields, and `null`.
