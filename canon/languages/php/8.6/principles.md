# PHP 8.6 principles

1. **Partial function application for reusable callbacks** — Use `?` or `...` placeholders to fix some arguments, for example `str_replace('a', 'b', ?)`. Keep the placeholders in one place so the call reads clearly.
2. **`clamp()` for bounds** — Use `clamp($value, $min, $max)` instead of nested `min`/`max` calls. It works on non-numeric values too.
3. **`\Time\Duration` for elapsed time** — Use it to measure stopwatch-style elapsed time rather than subtracting timestamps by hand.
4. **`SortDirection` in shared APIs** — Accept `SortDirection` instead of `'asc'`/`'desc'` strings in public signatures that libraries share.
5. **Readonly defaults** — Give readonly properties a default value when it is fixed, instead of assigning it in every constructor.
6. **Polling API only in event loops** — Use it through an event loop library (ReactPHP, AMPHP), not as a raw I/O loop in application code.
