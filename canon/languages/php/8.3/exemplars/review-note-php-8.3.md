# Exemplar: PHP 8.3 review note

`$data = json_decode($raw); if ($data === null) { ... }` only checks validity and does not use `$data`. Replace it with `if (!json_validate($raw)) { ... }`.
