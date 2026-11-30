<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/array-count-values.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

array_count_values

Counts the occurrences of each distinct value in an array

# Description

    array array_count_values(array $array)

`array_count_values` returns an array using the values of `array` (which must be `int`s or `string`s) as keys and their frequency in `array` as values.

# Parameters

`array`  
The array of values to count

# Return Values

Returns an associative array of values from `array` as keys and their count as value.

# Errors/Exceptions

Throws `E_WARNING` for every element which is not `string` or `int`.

# Examples

<div class="example">

<div class="title">

`array_count_values` example

</div>

```
<?php
$array = array(1, "hello", 1, "world", "hello");
print_r(array_count_values($array));
?>

    
```

    Array
    (
        [1] => 2
        [hello] => 2
        [world] => 1
    )

        

</div>

# See Also

`count`, `array_unique`, `array_values`, `count_chars`
