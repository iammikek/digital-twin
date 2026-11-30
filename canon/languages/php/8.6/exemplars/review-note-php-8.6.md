# Exemplar: PHP 8.6 review note

`$page = max(1, min($requested, $lastPage));` clamps a page number. Write `$page = clamp($requested, 1, $lastPage);`, which states the intent in one call.
