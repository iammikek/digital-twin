<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/array-uintersect-assoc.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

array_uintersect_assoc

Computes the intersection of arrays with additional index check, compares data by a callback function

# Description

    array array_uintersect_assoc(array $array, array $arrays, callable $value_compare_func)

Computes the intersection of arrays with additional index check, compares data by a callback function.

Note that the keys are used in the comparison unlike in `array_uintersect`. The data is compared by using a callback function.

# Parameters

`array`  
The first array.

`arrays`  
Arrays to compare against.

`value_compare_func`  

# Return Values

Returns an array containing all the values of `array` that are present in all the arguments.

# Examples

<div class="example">

<div class="title">

`array_uintersect_assoc` example

</div>

```
<?php
$array1 = array("a" => "green", "b" => "brown", "c" => "blue", "red");
$array2 = array("a" => "GREEN", "B" => "brown", "yellow", "red");

print_r(array_uintersect_assoc($array1, $array2, "strcasecmp"));
?>

    
```

    Array
    (
        [a] => green
    )

        

</div>

# See Also

`array_uintersect`, `array_intersect_assoc`, `array_intersect_uassoc`, `array_uintersect_uassoc`
