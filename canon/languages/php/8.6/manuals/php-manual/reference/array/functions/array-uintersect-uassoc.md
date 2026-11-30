<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/array-uintersect-uassoc.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

array_uintersect_uassoc

Computes the intersection of arrays with additional index check, compares data and indexes by separate callback functions

# Description

    array array_uintersect_uassoc(array $array1, array $arrays, callable $value_compare_func, callable $key_compare_func)

Computes the intersection of arrays with additional index check, compares data and indexes by separate callback functions.

# Parameters

`array1`  
The first array.

`arrays`  
Further arrays.

`value_compare_func`  

`key_compare_func`  
Key comparison callback function.

# Return Values

Returns an array containing all the values of `array1` that are present in all the arguments.

# Examples

<div class="example">

<div class="title">

`array_uintersect_uassoc` example

</div>

```
<?php
$array1 = array("a" => "green", "b" => "brown", "c" => "blue", "red");
$array2 = array("a" => "GREEN", "B" => "brown", "yellow", "red");

print_r(array_uintersect_uassoc($array1, $array2, "strcasecmp", "strcasecmp"));
?>

    
```

    Array
    (
        [a] => green
        [b] => brown
    )

        

</div>

# See Also

`array_uintersect`, `array_intersect_assoc`, `array_intersect_uassoc`, `array_uintersect_assoc`
