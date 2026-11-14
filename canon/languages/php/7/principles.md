# PHP 7 principles (sample)

1. **`__construct` only** — Do not use class-name constructors; they are deprecated/removed depending on minor version — treat PHP 5-style constructors as bugs in PHP 7 code.
2. **Scalar and return types** — Prefer `string`, `int`, `bool`, `float`, and return type declarations where they clarify contracts.
3. **`??` and `<=>`** — Use null coalesce and spaceship where they simplify intent.
4. **Exceptions over `false` soup** — New code should throw or return explicit result types; stop inventing sentinel `false` returns.
5. **No `mysql_*`** — Use PDO or mysqli; `mysql_*` is gone.
