<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-add.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_add

Add numbers

# Description

    GMP gmp_add(GMP $num1, GMP $num2)

Add two numbers.

# Parameters

`num1`  
The first summand (augend).

`num2`  
The second summand (addend).

# Return Values

A GMP number representing the sum of the arguments.

# Examples

<div class="example">

<div class="title">

`gmp_add` example

</div>

```
<?php
$sum = gmp_add("123456789012345", "76543210987655");
echo gmp_strval($sum) . "\n";
?>

    
```

    200000000000000

        

</div>
