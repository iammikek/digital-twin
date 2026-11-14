# Exemplar: PHP 5 constructor note

In this module the class `Widget` still uses `function Widget()` as its constructor. That is valid on PHP 5. Prefer adding `__construct` and leaving the old method as a thin alias only if something still calls it by name.
