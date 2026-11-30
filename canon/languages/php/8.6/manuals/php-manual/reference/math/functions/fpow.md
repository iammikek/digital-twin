<!-- Source: PHP Documentation, php/doc-en, reference/math/functions/fpow.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fpow

Raise one number to the power of another, according to IEEE 754

# Description

    float fpow(float $num, float $exponent)

Returns the floating point result of raising `num` to the power of `exponent`. If `num` is zero and `exponent` is less than zero, then `INF` is returned.

# Parameters

`num`  
The base to use.

`exponent`  
The exponent.

# Return Values

Returns a `float` corresponding to `$num$exponent`.

# Examples

<div id="function.fpow.example.basic" class="example">

<div class="title">

`fpow` example

</div>

```
<?php
var_dump(fpow(10, 2));
var_dump(fpow(0, -3));
var_dump(fpow(-1, 5.5));
?>

   
```

    float(100)
    float(INF)
    float(NAN)

       

</div>

# See Also

Exponentiation operator

\*\*

pow

fdiv

fmod
