# PHP 8.1 principles

1. **Enums over constant sets** — Use a backed `enum` for a fixed set of values. Type parameters as the enum, not as `string`.
2. **`readonly` for value objects** — Mark properties `readonly` when they are set once in the constructor. Do not add setters to value objects.
3. **First-class callable syntax** — Write `strlen(...)` or `$this->handle(...)` instead of `Closure::fromCallable` or string/array callables.
4. **`never` for functions that do not return** — Use it for functions that always throw or exit.
5. **`new` in initializers** — Allowed in default parameter values and attribute arguments; use it for injected defaults, not for hidden dependencies.
6. **Intersection types** — Use `A&B` when a parameter must implement both interfaces.
7. **`array_is_list()`** — Use it to check for sequential integer keys instead of hand-written loops.
