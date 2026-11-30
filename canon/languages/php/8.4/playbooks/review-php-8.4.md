# Playbook: first-pass review of PHP 8.4 code

1. Confirm the target is PHP 8.4.x.
2. Look for `Type $x = null` parameters and suggest `?Type $x = null`.
3. Look for getter/setter pairs that only pass values through; suggest property hooks or asymmetric visibility.
4. Look for `foreach` loops that search for one match; suggest `array_find`.
