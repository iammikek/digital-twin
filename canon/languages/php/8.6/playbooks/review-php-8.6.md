# Playbook: first-pass review of PHP 8.6 code

1. Confirm the target is PHP 8.6.x and that the runtime is 8.6, not an earlier version.
2. Look for nested `min`/`max` and suggest `clamp`.
3. Look for timestamp subtraction used for timing; suggest `\Time\Duration`.
4. Check public sort parameters use `SortDirection`.
5. Check readonly properties with fixed values get defaults.
