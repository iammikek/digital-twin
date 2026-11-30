<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-invert.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_invert

Inverse by modulo

# Description

    GMP gmp_invert(GMP $num1, GMP $num2)

Computes the inverse of `num1` modulo `num2`.

# Parameters

`num1`  

`num2`  

# Return Values

A GMP number on success or `false` if an inverse does not exist.

# Errors/Exceptions

Throws a DivisionByZeroError if `num2` is `0`.

Prior to PHP 8.0.0, `false` was returned instead.

# Examples

<div class="example">

<div class="title">

`gmp_invert` example

</div>

```
<?php
echo gmp_invert("5", "10"); // no inverse, outputs nothing, result is FALSE
$invert = gmp_invert("5", "11");
echo gmp_strval($invert) . "\n";
?>

    
```

    9

        

</div>
