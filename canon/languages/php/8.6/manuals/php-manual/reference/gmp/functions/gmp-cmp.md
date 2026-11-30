<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-cmp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_cmp

Compare numbers

# Description

    int gmp_cmp(GMP $num1, GMP $num2)

Compares two numbers.

# Parameters

`num1`  

`num2`  

# Return Values

Returns a positive value if `a > b`, zero if `a = b` and a negative value if `a < b`.

# Examples

<div class="example">

<div class="title">

`gmp_cmp` example

</div>

```
<?php
$cmp1 = gmp_cmp("1234", "1000"); // greater than
$cmp2 = gmp_cmp("1000", "1234"); // less than
$cmp3 = gmp_cmp("1234", "1234"); // equal to

echo "$cmp1 $cmp2 $cmp3\n";
?>

   
```

    1 -1 0

       

</div>
