# PHP 5 principles (sample)

1. **Old-style constructors** — A method named after the class can act as the constructor; prefer `__construct` when available, but expect legacy `function ClassName()` in older code.
2. **No scalar type hints** — Parameters are untyped or class/array typed only; do not assume `string`/`int` hints exist.
3. **Exceptions exist, but many APIs return `false`** — Check return values; do not assume throwable failures everywhere.
4. **`each()` / `create_function()` / `mysql_*` may appear** — Treat them as legacy; migrate rather than extend.
5. **Namespaces optional** — Much PHP 5 code lives in the global namespace; PSR-4 autoload is not a given.
