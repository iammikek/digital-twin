# Exemplar: PHP 8.5 review note

`$slug = strtolower(trim(strip_tags($title)));` reads inside-out. Write `$slug = $title |> strip_tags(...) |> trim(...) |> strtolower(...);` so the steps read in order. Each step takes one argument, so the pipe works.
