<!-- Source: PHP Documentation, php/doc-en, reference/bc/functions/bcsqrt.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

bcsqrt

Get the square root of an arbitrary precision number

# Description

    string bcsqrt(string $num, [int $scale = null])

Return the square root of `num`.

# Parameters

`num`  
The operand, as a well-formed BCMath numeric string.

# Return Values

Returns the square root as a well-formed BCMath numeric string.

# Errors/Exceptions

This function throws a `ValueError` in the following cases: `num` is not a well-formed BCMath numeric string, `num` is less than `0`, `scale` is outside the valid range

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | If `num` is not a well-formed BCMath numeric string, or less than `0`, a `ValueError` is thrown. Previously, `E_WARNING` was raised instead. |
| 8.0.0 | `scale` now needs to be between `0` and `2147483647`; previously, negative scales have been silently treated as `0`. |
| 8.0.0 | `scale` is now nullable. |

# Examples

<div class="example">

<div class="title">

`bcsqrt` example

</div>

```
<?php

echo bcsqrt('2', 3); // 1.414

?>

   
```

</div>

# See Also

`bcpow`, BcMath\Number::sqrt
