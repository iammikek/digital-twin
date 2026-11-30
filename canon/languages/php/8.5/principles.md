# PHP 8.5 principles

1. **Pipe for left-to-right chains** — Use `|>` when a value passes through several single-argument callables. Do not use it when a step needs more than one argument.
2. **URI extension for new URL handling** — Use `Uri\Rfc3986\Uri` (RFC 3986) or the WHATWG URL classes for parsing and modifying URLs. Leave `parse_url` in older code.
3. **`clone` with for immutable updates** — Use `clone($obj, ['field' => $value])` in "with-er" methods on readonly classes.
4. **`#[\NoDiscard]` for results that must be used** — Mark functions whose return value is the point of the call (validation results, new objects).
5. **Persistent cURL share handles** — Only persist a share handle when the hosts and options are stable across requests.
