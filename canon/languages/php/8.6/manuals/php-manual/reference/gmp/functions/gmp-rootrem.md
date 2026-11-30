<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-rootrem.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_rootrem

Take the integer part and remainder of nth root

# Description

    array gmp_rootrem(GMP $num, int $nth)

Takes the `nth` root of `num` and returns the integer component and remainder of the result.

# Parameters

`num`  

`nth`  
The positive root to take of `num`.

# Return Values

A two element array, where the first element is the integer component of the root, and the second element is the remainder, both represented as GMP numbers.

# Errors/Exceptions

Throws a ValueError if `nth` is less than `1`, or if `nth` is even and `num` is negative.

Prior to PHP 8.0.0, an `E_WARNING` was raised instead.
