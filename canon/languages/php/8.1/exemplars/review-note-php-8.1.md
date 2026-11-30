# Exemplar: PHP 8.1 review note

`Status` is a set of string constants and `setStatus(string $status)` accepts any string. Make it `enum Status: string { case Draft = 'draft'; ... }` and type the parameter as `Status`, so an invalid value fails at the call site.
