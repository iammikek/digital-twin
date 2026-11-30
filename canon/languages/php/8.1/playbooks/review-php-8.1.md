# Playbook: first-pass review of PHP 8.1 code

1. Confirm the target is PHP 8.1.x.
2. Look for constant sets (`const DRAFT = 'draft'`) that should be enums.
3. Check value objects and DTOs: are their properties `readonly` where they should be?
4. Look for `Closure::fromCallable` and suggest first-class callable syntax.
5. Check functions that always throw are typed `never`.
