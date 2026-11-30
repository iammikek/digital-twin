# Exemplar: PHP 8.2 review note

`$user->lastLogin = now();` writes to a property that is not declared on `User`. On 8.2 this is deprecated and will be an error later. Declare `public ?DateTimeImmutable $lastLogin = null;` on the class.
