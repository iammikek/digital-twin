# Playbook: first-pass review of PHP 8.5 code

1. Confirm the target is PHP 8.5.x.
2. Look for long nested calls that a pipe chain would read better, and check each step takes one argument.
3. Check new URL parsing uses the URI extension.
4. Look for "with-er" methods that rebuild a whole object by hand; suggest `clone` with.
5. Check result-returning functions whose callers discard the result; suggest `#[\NoDiscard]`.
