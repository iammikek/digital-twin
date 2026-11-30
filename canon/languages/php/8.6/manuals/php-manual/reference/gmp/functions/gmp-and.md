<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-and.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_and

Bitwise AND

# Description

    GMP gmp_and(GMP $num1, GMP $num2)

Calculates bitwise AND of two GMP numbers.

# Parameters

`num1`  

`num2`  

# Return Values

A GMP number representing the bitwise `AND` comparison.

# Examples

<div class="example">

<div class="title">

`gmp_and` example

</div>

```
<?php
$and1 = gmp_and("0xfffffffff4", "0x4");
$and2 = gmp_and("0xfffffffff4", "0x8");
echo gmp_strval($and1) . "\n";
echo gmp_strval($and2) . "\n";
?>

   
```

    4
    0

       

</div>
