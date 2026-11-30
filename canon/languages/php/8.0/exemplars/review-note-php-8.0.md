# Exemplar: PHP 8.0 review note

The `Order` class lists `$total` and `$currency` as fields, then assigns them in the constructor. Promote both into the constructor signature (`public function __construct(public int $total, public string $currency)`), which removes the duplicate declarations.
