<!-- Source: PHP Documentation, php/doc-en, reference/bc/functions/bcdivmod.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

bcdivmod

Get the quotient and modulus of an arbitrary precision number

# Description

    array bcdivmod(string $num1, string $num2, [int $scale = null])

Get the quotient and remainder of dividing `num1` by `num2`.

# 

# Return Values

Returns an indexed `array` where the first element is the quotient as a `string` and the second element is the remainder as a `string`.

# Examples

<div class="example">

<div class="title">

`bcdivmod` example

</div>

```
<?php
bcscale(0);

[$quot, $rem] = bcdivmod('5',  '3');
echo $quot; // 1
echo $rem;  // 2

[$quot, $rem] = bcdivmod('5',  '-3');
echo $quot; // -1
echo $rem;  // 2

[$quot, $rem] = bcdivmod('-5',  '3');
echo $quot; // -1
echo $rem;  // -2

[$quot, $rem] = bcdivmod('-5',  '-3');
echo $quot; // 1
echo $rem;  // -2
?>

   
```

</div>

<div class="example">

<div class="title">

`bcdivmod` with decimals

</div>

```
<?php
[$quot, $rem] = bcdivmod('5.7', '1.3', 1);
echo $quot; // 4
echo $rem;  // 0.5
?>

   
```

</div>

# See Also

bcdiv

bcmod

BcMath\Number::divmod
