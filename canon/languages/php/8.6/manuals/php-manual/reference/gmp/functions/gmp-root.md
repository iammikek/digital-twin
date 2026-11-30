<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-root.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_root

Take the integer part of nth root

# Description

    GMP gmp_root(GMP $num, int $nth)

Takes the `nth` root of `num` and returns the integer component of the result.

# Parameters

`num`  

`nth`  
The positive root to take of `num`.

# Return Values

The integer component of the resultant root, as a GMP number.

# Errors/Exceptions

Throws a ValueError if `nth` is less than `1`, or if `nth` is even and `num` is negative.

Prior to PHP 8.0.0, an `E_WARNING` was raised instead.
