<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-or.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_or

Bitwise OR

# Description

    GMP gmp_or(GMP $num1, GMP $num2)

Calculates bitwise inclusive OR of two GMP numbers.

# Parameters

`num1`  

`num2`  

# Return Values

# Examples

<div class="example">

<div class="title">

`gmp_or` example

</div>

```
<?php
$or1 = gmp_or("0xfffffff2", "4");
echo gmp_strval($or1, 16) . "\n";
$or2 = gmp_or("0xfffffff2", "2");
echo gmp_strval($or2, 16) . "\n";
?>

    
```

    fffffff6
    fffffff2

        

</div>
