<!-- Source: PHP Documentation, php/doc-en, reference/math/functions/abs.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

abs

Absolute value

# Description

    int abs(int $num)

Returns the absolute value of `num`.

# Parameters

`num`  
The numeric value to process

# Return Values

The absolute value of `num`. If the argument `num` is of type `float`, the return type is also `float`, otherwise it is `int` (as `float` usually has a bigger value range than `int`).

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `num` no longer accepts internal objects which support numeric conversion. |

# Examples

<div class="example">

<div class="title">

`abs` example

</div>

```
<?php
var_dump(abs(-4.2));
var_dump(abs(5));
var_dump(abs(-5));
?>

    
```

    float(4.2)
    int(5)
    int(5)

        

</div>

# See Also

`gmp_abs`, `gmp_sign`
