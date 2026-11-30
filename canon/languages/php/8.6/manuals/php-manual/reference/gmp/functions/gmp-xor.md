<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-xor.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_xor

Bitwise XOR

# Description

    GMP gmp_xor(GMP $num1, GMP $num2)

Calculates bitwise exclusive OR (XOR) of two GMP numbers.

# Parameters

`num1`  

`num2`  

# Return Values

# Examples

<div class="example">

<div class="title">

`gmp_xor` example

</div>

```
<?php
$xor1 = gmp_init("1101101110011101", 2);
$xor2 = gmp_init("0110011001011001", 2);

$xor3 = gmp_xor($xor1, $xor2);

echo gmp_strval($xor3, 2) . "\n";
?>

    
```

    1011110111000100

        

</div>
