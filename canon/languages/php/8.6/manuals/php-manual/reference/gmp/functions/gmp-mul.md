<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-mul.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_mul

Multiply numbers

# Description

    GMP gmp_mul(GMP $num1, GMP $num2)

Multiplies `num1` by `num2` and returns the result.

# Parameters

`num1`  
A number that will be multiplied by `num2`.

`num2`  
A number that will be multiplied by `num1`.

# Return Values

# Examples

<div class="example">

<div class="title">

`gmp_mul` example

</div>

```
<?php
$mul = gmp_mul("12345678", "2000");
echo gmp_strval($mul) . "\n";
?>

    
```

    24691356000

        

</div>
