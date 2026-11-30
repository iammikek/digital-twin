<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-abs.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_abs

Absolute value

# Description

    GMP gmp_abs(GMP $num)

Get the absolute value of a number.

# Parameters

`num`  

# Return Values

Returns the absolute value of `num`, as a GMP number.

# Examples

<div class="example">

<div class="title">

`gmp_abs` example

</div>

```
<?php
$abs1 = gmp_abs("274982683358");
$abs2 = gmp_abs("-274982683358");

echo gmp_strval($abs1) . "\n";
echo gmp_strval($abs2) . "\n";
?>

    
```

    274982683358
    274982683358

        

</div>
