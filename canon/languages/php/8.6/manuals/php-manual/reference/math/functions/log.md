<!-- Source: PHP Documentation, php/doc-en, reference/math/functions/log.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

log

Natural logarithm

# Description

    float log(float $num, [float $base = M_E])

If the optional `base` parameter is specified, `log` returns log<sub>base</sub> `num`, otherwise `log` returns the natural logarithm of `num`.

# Parameters

`num`  
The value to calculate the logarithm for

`base`  
The optional logarithmic base to use (defaults to 'e' and so to the natural logarithm).

# Return Values

The logarithm of `num` to `base`, if given, or the natural logarithm.

# Errors/Exceptions

Throws a ValueError if `base` is less than or equal to `0`.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Now throws a ValueError if `base` is less than or equal to `0`. Previously, an `E_WARNING` was raised and `false` was returned. |

# See Also

`log10`, `exp`, `pow`, `error_log`
