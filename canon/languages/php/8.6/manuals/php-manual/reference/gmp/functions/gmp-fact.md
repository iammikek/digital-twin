<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-fact.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_fact

Factorial

# Description

    GMP gmp_fact(GMP $num)

Calculates factorial (`num!`) of `num`.

# Parameters

`num`  
The factorial number.

# Return Values

# Errors/Exceptions

Throws a ValueError if `num` is negative.

Prior to PHP 8.0.0, an `E_WARNING` was raised instead.

# Examples

<div class="example">

<div class="title">

`gmp_fact` example

</div>

```
<?php
$fact1 = gmp_fact(5); // 5 * 4 * 3 * 2 * 1
echo gmp_strval($fact1) . "\n";

$fact2 = gmp_fact(50); // 50 * 49 * 48, ... etc
echo gmp_strval($fact2) . "\n";
?>

    
```

    120
    30414093201713378043612608166064768844377641568960512000000000000

        

</div>
