<!-- Source: PHP Documentation, php/doc-en, reference/bc/functions/bccomp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

bccomp

Compare two arbitrary precision numbers

# Description

    int bccomp(string $num1, string $num2, [int $scale = null])

Compares `num1` to `num2` and returns the result of the comparison as an integer.

# 

# Return Values

Returns `0` if both operands are equal, `1` if `num1` is greater than `num2`, `-1` otherwise.

# Changelog

| Version | Description              |
|---------|--------------------------|
| 8.0.0   | `scale` is now nullable. |

# Examples

<div class="example">

<div class="title">

`bccomp` example

</div>

```
<?php

echo bccomp('1', '2') . "\n";   // -1
echo bccomp('1.00001', '1', 3); // 0
echo bccomp('1.00001', '1', 5); // 1

?>

   
```

</div>

# See Also

BcMath\Number::compare
