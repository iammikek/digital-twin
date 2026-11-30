<!-- Source: PHP Documentation, php/doc-en, reference/math/functions/intdiv.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

intdiv

Integer division

# Description

    int intdiv(int $num1, int $num2)

Returns the integer quotient of the division of `num1` by `num2`.

# Parameters

`num1`  
Number to be divided.

`num2`  
Number which divides the `num1`.

# Return Values

The integer quotient of the division of `num1` by `num2`.

# Errors/Exceptions

If `num2` is `0`, a `DivisionByZeroError` exception is thrown. If the `num1` is `PHP_INT_MIN` and the `num2` is `-1`, then an `ArithmeticError` exception is thrown.

# Examples

<div class="example">

<div class="title">

`intdiv` example

</div>

```
<?php
var_dump(intdiv(3, 2));
var_dump(intdiv(-3, 2));
var_dump(intdiv(3, -2));
var_dump(intdiv(-3, -2));
var_dump(intdiv(PHP_INT_MAX, PHP_INT_MAX));
var_dump(intdiv(PHP_INT_MIN, PHP_INT_MIN));
?>

    
```

    int(1)
    int(-1)
    int(-1)
    int(1)
    int(1)
    int(1)

        

</div>

<div class="example">

<div class="title">

`intdiv` Example With Invalid Divisor

</div>

```
<?php
try {
    intdiv(PHP_INT_MIN, -1);
} catch (Error $e) {
    echo get_class($e), ': ', $e->getMessage(), PHP_EOL;
}

try {
    intdiv(1, 0);
} catch (Error $e) {
    echo get_class($e), ': ', $e->getMessage(), PHP_EOL;
}
?>

    
```

    ArithmeticError: Division of PHP_INT_MIN by -1 is not an integer
    DivisionByZeroError: Division by zero

        

</div>

# See Also

[`/`](#language.operators.arithmetic) - Floating-point division, [`%`](#language.operators.arithmetic) - Integer modulus, `fmod` - Floating-point modulo
