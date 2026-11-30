<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-intval.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_intval

Convert GMP number to integer

# Description

    int gmp_intval(GMP $num)

This function converts GMP number into native PHP `int`s.

# Parameters

`num`  

# Return Values

The `int` value of `num`.

# Examples

<div class="example">

<div class="title">

`gmp_intval` example

</div>

```
<?php
// displays correct result
echo gmp_intval("2147483647") . "\n";

// displays wrong result, above PHP integer limit
echo gmp_intval("2147483648") . "\n";

// displays correct result
echo gmp_strval("2147483648") . "\n";
?>

    
```

    2147483647
    2147483647
    2147483648

        

</div>

# Notes

> [!WARNING]
> This function returns a useful result only if the number actually fits the PHP integer (i.e., signed long type). To simply print the GMP number, use `gmp_strval`.
