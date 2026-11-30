<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/array-sum.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

array_sum

Calculate the sum of values in an array

# Description

    int array_sum(array $array)

`array_sum` returns the sum of values in an array.

# Parameters

`array`  
The input array.

# Return Values

Returns the sum of values as an integer or float; `0` if the `array` is empty.

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | Now emits `E_WARNING` when `array` values cannot be converted to `int` or `float`. Previously `array`s and `object`s where ignored whilst every other value was cast to `int`. Moreover, objects that define a numeric cast (e.g. `GMP`) are now cast instead of ignored. |

# Examples

<div class="example">

<div class="title">

`array_sum` examples

</div>

```
<?php
$a = array(2, 4, 6, 8);
echo "sum(a) = " . array_sum($a) . "\n";

$b = array("a" => 1.2, "b" => 2.3, "c" => 3.4);
echo "sum(b) = " . array_sum($b) . "\n";
?>

    
```

    sum(a) = 20
    sum(b) = 6.9

        

</div>
