<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/array-values.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

array_values

Return all the values of an array

# Description

    array array_values(array $array)

`array_values` returns all the values from the `array` and indexes the array numerically.

# Parameters

`array`  
The array.

# Return Values

Returns an indexed array of values.

# Examples

<div class="example">

<div class="title">

`array_values` example

</div>

```
<?php
$array = array("size" => "XL", "color" => "gold");
print_r(array_values($array));
?>

    
```

```
Array
(
    [0] => XL
    [1] => gold
)

    
```

</div>

# See Also

`array_keys`, `array_combine`
