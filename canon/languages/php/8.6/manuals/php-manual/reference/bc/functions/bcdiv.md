<!-- Source: PHP Documentation, php/doc-en, reference/bc/functions/bcdiv.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

bcdiv

Divide two arbitrary precision numbers

# Description

    string bcdiv(string $num1, string $num2, [int $scale = null])

Divides `num1` by `num2`.

# Parameters

`num1`  
The dividend, as a string.

`num2`  
The divisor, as a string.

# Return Values

Returns the result of the division as a string.

# 

This function throws a DivisionByZeroError exception if `num2` is `0`.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `scale` is now nullable. |
| 8.0.0 | Dividing by `0` now throws a DivisionByZeroError exception instead of returning `null`. |

# Examples

<div class="example">

<div class="title">

`bcdiv` example

</div>

```
<?php

echo bcdiv('105', '6.55957', 3);  // 16.007

?>

   
```

</div>

# See Also

`bcdivmod`, `bcmod`, `bcmul`, BcMath\Number::div
