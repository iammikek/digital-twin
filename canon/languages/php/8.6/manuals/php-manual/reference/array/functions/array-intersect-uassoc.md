<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/array-intersect-uassoc.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

array_intersect_uassoc

Computes the intersection of arrays with additional index check, compares indexes by a callback function

# Description

    array array_intersect_uassoc(array $array, array $arrays, callable $key_compare_func)

`array_intersect_uassoc` returns an array containing all the values of `array` that are present in all the arguments. Note that the keys are used in the comparison unlike in `array_intersect`.

# Parameters

`array`  
Initial array for comparison of the arrays.

`arrays`  
Arrays to compare keys against.

`key_compare_func`  

# Return Values

Returns the values of `array` whose values exist in all of the arguments.

# Examples

<div class="example">

<div class="title">

`array_intersect_uassoc` example

</div>

```
<?php
$array1 = array("a" => "green", "b" => "brown", "c" => "blue", "red");
$array2 = array("a" => "GREEN", "B" => "brown", "yellow", "red");

print_r(array_intersect_uassoc($array1, $array2, "strcasecmp"));
?>

    
```

    Array
    (
        [b] => brown
    )

        

</div>

# See Also

`array_intersect`, `array_intersect_assoc`, `array_uintersect_assoc`, `array_uintersect_uassoc`, `array_intersect_key`, `array_intersect_ukey`
