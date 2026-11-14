# Playbook: first-pass review of PHP 7 code

1. Confirm target is PHP 7.x (and which minor).
2. Reject class-name constructors; require `__construct`.
3. Prefer scalar/return types on new public APIs.
4. Ban `mysql_*` and other removed extensions.
5. Suggest `??` where nested isset chains obscure intent.
