<!-- Source: PHP Documentation, php/doc-en, reference/math/functions/exp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

exp

Calculates the exponent of

e

# Description

    float exp(float $num)

Returns `e` raised to the power of `num`.

> [!NOTE]
> '`e`' is the base of the natural system of logarithms, or approximately 2.718282.

# Parameters

`num`  
The argument to process

# Return Values

'e' raised to the power of `num`

# Examples

<div class="example">

<div class="title">

`exp` example

</div>

```
<?php
echo exp(12), PHP_EOL;
echo exp(5.7);
?>

    
```

    162754.791419
    298.86740096706

        

</div>

# See Also

`log`, `pow`
