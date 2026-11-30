<!-- Source: PHP Documentation, php/doc-en, reference/bc/functions/bcmod.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

bcmod

Get modulus of an arbitrary precision number

# Description

    string bcmod(string $num1, string $num2, [int $scale = null])

Get the remainder of dividing `num1` by `num2`. The result has the same sign as `num1`.

# 

# Return Values

Returns the modulus as a string.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `scale` is now nullable. |
| 8.0.0 | Dividing by `0` now throws a DivisionByZeroError exception instead of returning null. |
| 7.2.0 | `num1` and `num2` are no longer truncated to integer, so now the behavior of `bcmod` follows `fmod` rather than the `%` operator. |
| 7.2.0 | The `scale` parameter was added. |

# Examples

<div class="example">

<div class="title">

`bcmod` example

</div>

```
<?php
bcscale(0);
echo bcmod( '5',  '3'); //  2
echo bcmod( '5', '-3'); //  2
echo bcmod('-5',  '3'); // -2
echo bcmod('-5', '-3'); // -2
?>

   
```

</div>

<div class="example">

<div class="title">

`bcmod` with decimals

</div>

```
<?php
bcscale(1);
echo bcmod('5.7', '1.3'); // 0.5 as of PHP 7.2.0; 0 previously
?>

   
```

</div>

# See Also

`bcdiv`, `bcdivmod`, BcMath\Number::mod
