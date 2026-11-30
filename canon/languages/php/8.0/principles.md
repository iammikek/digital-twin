# PHP 8.0 principles

1. **Union types and `mixed`** — Declare union types (`int|string`) instead of relying on docblocks. Use `mixed` only when the value truly can be anything.
2. **Constructor property promotion** — Declare and assign promoted properties in the constructor signature for simple value holders.
3. **`match` over `switch` for value mapping** — `match` compares strictly and throws `UnhandledMatchError` when no arm fits; use it when you map values to results.
4. **Nullsafe `?->` for optional chains** — Prefer `$user?->address?->city` to nested `isset` checks, and keep the result type nullable.
5. **Named arguments for readability** — Use them on calls with several optional parameters or boolean flags.
6. **Attributes replace docblock annotations** — Use `#[Attribute]` syntax for metadata that tools read at runtime.
7. **`str_contains`, `str_starts_with`, `str_ends_with`** — Use these instead of `strpos` comparisons.
8. **Remove code relying on 7.x removals** — Anything deprecated in 7.4 and removed in 8.0 (such as `each()`) is a bug on this pack's target.
