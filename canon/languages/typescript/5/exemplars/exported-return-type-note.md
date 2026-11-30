# Exemplar: review note on exported return types

`export function loadConfig()` has no return type. The body currently returns `Config | undefined`, but nothing in the signature says so. Add `: Config | undefined` (or make it throw and return `Config`) so a later edit cannot change what callers receive without the diff showing it.
