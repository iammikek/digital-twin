<!-- Source: PHP Documentation, php/doc-en, reference/math/functions/atan2.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

atan2

Arc tangent of two variables

# Description

    float atan2(float $y, float $x)

This function calculates the arc tangent of the two variables `x` and `y`. It is similar to calculating the arc tangent of `y` / `x`, except that the signs of both arguments are used to determine the quadrant of the result.

The function returns the result in radians, which is between -PI and PI (inclusive).

# Parameters

`y`  
Dividend parameter

`x`  
Divisor parameter

# Return Values

The arc tangent of `y`/`x` in radians.

# See Also

`atan`
