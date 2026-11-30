<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/array-intersect.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

array_intersect

Computes the intersection of arrays

# Description

    array array_intersect(array $array, array $arrays)

`array_intersect` returns an array containing all the values of `array` that are present in all the arguments. Note that keys are preserved.

# Parameters

`array`  
The array with master values to check.

`arrays`  
Arrays to compare values against.

# Return Values

Returns an array containing all of the values in `array` whose values exist in all of the parameters.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`array_intersect` example

</div>

```
<?php
$array1 = array("a" => "green", "red", "blue");
$array2 = array("b" => "green", "yellow", "red");
$result = array_intersect($array1, $array2);
print_r($result);
?>

    
```

```
Array
(
    [a] => green
    [0] => red
)

    
```

</div>

# Notes

> [!NOTE]
> Two elements are considered equal if and only if `(string) $elem1 === (string) $elem2`. In words: when the string representation is the same.

# See Also

`array_intersect_assoc`, `array_diff`, `array_diff_assoc`
