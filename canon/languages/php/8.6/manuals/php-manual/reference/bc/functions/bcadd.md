<!-- Source: PHP Documentation, php/doc-en, reference/bc/functions/bcadd.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

bcadd

Add two arbitrary precision numbers

# Description

    string bcadd(string $num1, string $num2, [int $scale = null])

Sums `num1` and `num2`.

# Parameters

`num1`  
The left operand, as a string.

`num2`  
The right operand, as a string.

`scale`  
This parameter is used to set the number of digits after the decimal place in the result. If `null`, it will default to the default scale set with `bcscale`, or fallback to the value of the [`bcmath.scale`](#ini.bcmath.scale) INI directive.

# Return Values

The sum of the two operands, as a string.

# Errors/Exceptions

This function throws a ValueError in the following cases: `num1` or `num2` is not a well-formed BCMath numeric string., `scale` is outside the valid range.

# Changelog

| Version | Description              |
|---------|--------------------------|
| 8.0.0   | `scale` is now nullable. |

# Examples

<div class="example">

<div class="title">

`bcadd` example

</div>

```
<?php

$a = '1.234';
$b = '5';

echo bcadd($a, $b);     // 6
echo bcadd($a, $b, 4);  // 6.2340

?>

   
```

</div>

# See Also

`bcsub`, BcMath\Number::add
