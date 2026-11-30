# PHP 8.3 principles

1. **Type class constants** — Write `const string NAME = 'x';` so the constant's type is checked.
2. **`#[\Override]` on overrides** — Mark every method that overrides a parent or interface method, so a rename in the parent is caught.
3. **`json_validate()` when you only need validity** — Use it instead of `json_decode` plus a null check when you do not need the data.
4. **Dynamic class constant fetch** — Use `constant('Foo::' . $name)` for runtime lookup, and keep the list of names bounded.
5. **`mb_str_pad()` for multibyte padding** — Use it instead of `str_pad` for strings with non-ASCII characters.
