<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-perfect-power.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_perfect_power

Perfect power check

# Description

    bool gmp_perfect_power(GMP $num)

Checks whether `num` is a perfect power.

# Parameters

`num`  

# Return Values

Returns `true` if `num` is a perfect power, `false` otherwise.

A negative `num` can only be a perfect power with an odd exponent: this function returns `true` for `-8` and `false` for `-4`.

# See Also

gmp_perfect_square
