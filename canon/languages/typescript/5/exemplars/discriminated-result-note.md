# Exemplar: review note on result types

This returns `{ ok: boolean; data?: User; error?: string }`, so callers can read `data` when `ok` is false and nothing stops them. Replace it with `{ ok: true; data: User } | { ok: false; error: string }`. Then the compiler forces the failure branch to be handled before `data` is read.
