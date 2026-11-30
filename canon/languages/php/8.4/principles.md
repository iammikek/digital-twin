# PHP 8.4 principles

1. **Property hooks over getter/setter pairs** — Use `get`/`set` hooks on a property when you need computed values or validation. Do not add `getX()`/`setX()` pairs by default.
2. **Asymmetric visibility for read-only-from-outside state** — Write `public private(set) int $count` when code outside the class may read but not write.
3. **`array_find`, `array_find_key`, `array_any`, `array_all`** — Use them for searches and checks instead of `foreach` with `break`.
4. **Explicit nullable types** — Write `?Type $x = null`, not `Type $x = null`. The implicit form is deprecated.
5. **`#[\Deprecated]` for deprecated APIs in your own code** — Mark them so IDEs flag call sites.
