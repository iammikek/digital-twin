# Exemplar: PHP 8.4 review note

`class Account { private int $balance; public function getBalance(): int { return $this->balance; } }` exposes a getter for a value that never changes from outside. Use `public private(set) int $balance;` and remove the getter.
