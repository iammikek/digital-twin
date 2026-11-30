<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/array-product.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

array_product

Calculate the product of values in an array

# Description

    int array_product(array $array)

`array_product` returns the product of values in an array.

# Parameters

`array`  
The array.

# Return Values

Returns the product as an integer or float.

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | Now emits `E_WARNING` when `array` values cannot be converted to `int` or `float`. Previously `array`s and `object`s where ignored whilst every other value was cast to `int`. Moreover, objects that define a numeric cast (e.g. `GMP`) are now cast instead of ignored. |

# Examples

<div class="example">

<div class="title">

`array_product` examples

</div>

```
<?php

$a = array(2, 4, 6, 8);
echo "product(a) = " . array_product($a) . "\n";
echo "product(array()) = " . array_product(array()) . "\n";

?>

    
```

    product(a) = 384
    product(array()) = 1

        

</div>
