<!-- Source: PHP Documentation, php/doc-en, reference/math/functions/fmod.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fmod

Returns the floating point remainder (modulo) of the division of the arguments

# Description

    float fmod(float $num1, float $num2)

Returns the floating point remainder of dividing the dividend (`num1`) by the divisor (`num2`). The remainder (`r`) is defined as: num1 = i \* num2 + r, for some integer `i`. If `num2` is non-zero, `r` has the same sign as `num1` and a magnitude less than the magnitude of `num2`.

# Parameters

`num1`  
The dividend

`num2`  
The divisor

# Return Values

The floating point remainder of `num1`/`num2`. `NAN` (`float`) if the second argument is 0.

# Examples

<div class="example">

<div class="title">

Using `fmod`

</div>

```
<?php
$x = 5.7;
$y = 1.3;
$r = fmod($x, $y);
// $r equals 0.5, because 4 * 1.3 + 0.5 = 5.7

var_dump($x, $y, $r);
?>

    
```

</div>

# See Also

[`/`](#language.operators.arithmetic) - Floating-point division, [`%`](#language.operators.arithmetic) - Integer modulus, `intdiv` - Integer division
