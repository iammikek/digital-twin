# Playbook: first-pass review of PHP 8.2 code

1. Confirm the target is PHP 8.2.x.
2. Look for dynamic property writes on non-`stdClass` objects; ask for declared properties.
3. Check classes that are fully readonly and suggest `readonly class`.
4. Check password, token, and key parameters have `#[\SensitiveParameter]`.
5. Check for `utf8_encode`/`utf8_decode`.
