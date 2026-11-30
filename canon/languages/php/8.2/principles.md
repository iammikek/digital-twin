# PHP 8.2 principles

1. **Readonly classes when every property is readonly** — Declare `readonly class` for immutable value objects instead of repeating `readonly` on each property.
2. **DNF types for complex unions** — Write `(A&B)|null` where a plain union or intersection is not enough.
3. **Declare every property** — Dynamic properties are deprecated on classes (only `stdClass` allows them). Declare them, or use a typed array.
4. **`#[\SensitiveParameter]` for secrets** — Mark passwords and tokens so stack traces do not print them.
5. **`true` as a type** — Use it in return types only where the function returns `true` or throws.
6. **Stop using `utf8_encode`/`utf8_decode`** — Use `mb_convert_encoding` with an explicit encoding.
