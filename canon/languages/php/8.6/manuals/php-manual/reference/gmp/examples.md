<!-- Source: PHP Documentation, php/doc-en, reference/gmp/examples.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Examples

<div class="example">

<div class="title">

Factorial function using GMP

</div>

```
<?php
function fact($x) 
{
    $return = 1;
    for ($i=2; $i <= $x; $i++) {
        $return = gmp_mul($return, $i);
    }
    return $return;
}

echo gmp_strval(fact(1000)) . "\n";
?>

   
```

</div>

This will calculate factorial of 1000 (pretty big number) very fast.
