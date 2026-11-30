<!-- Source: PHP Documentation, php/doc-en, reference/bc/bcmath/number/compare.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

BcMath\Number::compare

Compares two arbitrary precision numbers

# Description

    int BcMath\Number::compare(BcMath\Number $num, [int $scale = null])

Compare two arbitrary precision numbers. This method behaves similar to the [spaceship operator](#language.operators.comparison).

# Parameters

`num`  
The value to be compared to.

`scale`  
Specify the `scale` to use for comparison. If `null`, all digits are used in the comparison.

# Return Values

Returns `0` if the two numbers are equal, `1` if `$this` is greater than `num`, `-1` otherwise.

# Examples

<div class="example">

<div class="title">

BcMath\Number::compare example when `scale` is not specified

</div>

```
<?php
$number = new BcMath\Number('1.234');

var_dump(
    $number->compare(new BcMath\Number('1.234')),
    $number->compare('1.23400'),
    $number->compare('1.23401'),
    $number->compare(1),
);
?>

   
```

    int(0)
    int(0)
    int(-1)
    int(1)

       

</div>

<div class="example">

<div class="title">

BcMath\Number::compare example of explicitly specifying `scale`

</div>

```
<?php
$number = new BcMath\Number('1.234');

var_dump(
    $number->compare(new BcMath\Number('1.299'), 1),
    $number->compare('1.24', 2),
    $number->compare('1.22', 2),
    $number->compare(1, 0),
);
?>

   
```

    int(0)
    int(-1)
    int(1)
    int(0)

       

</div>

# See Also

bccomp
