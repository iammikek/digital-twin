# Playbook: first-pass review of PHP 8.0 code

1. Confirm the target is PHP 8.0.x and that the project's `composer.json` platform matches.
2. Check public method signatures declare union or nullable types instead of docblock-only types.
3. Look for `switch` statements that only map values; suggest `match`.
4. Check for `strpos(...) !== false` used as a containment test; suggest `str_contains`.
5. Check removed 7.x functions and extensions are gone.
