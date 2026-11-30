# Playbook: first-pass review of PHP 8.3 code

1. Confirm the target is PHP 8.3.x.
2. Check class constants have types.
3. Check overriding methods carry `#[\Override]`.
4. Look for `json_decode` used only for validity checks; suggest `json_validate`.
5. Check `str_pad` used on user-visible multibyte text.
