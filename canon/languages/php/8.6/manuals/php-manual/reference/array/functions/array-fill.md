<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/array-fill.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

array_fill

Fill an array with values

# Description

    array array_fill(int $start_index, int $count, mixed $value)

Fills an array with `count` entries of the value of the `value` parameter, keys starting at the `start_index` parameter.

# Parameters

`start_index`  
The first index of the returned array.

If `start_index` is negative, the first index of the returned array will be `start_index` and the following indices will start from zero prior to PHP 8.0.0; as of PHP 8.0.0, negative keys are incremented normally (see [example](#function.array-fill.example.negative-start-index)).

`count`  
Number of elements to insert. Must be greater than or equal to zero, and less than or equal to `2147483647`.

`value`  
Value to use for filling

# Return Values

Returns the filled array

# Errors/Exceptions

Throws a `ValueError` if `count` is out of range.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `array_fill` now throws a `ValueError` if `count` is out of range; previously `E_WARNING` was raised, and the function returned `false`. |

# Examples

<div id="function.array-fill.example.basic" class="example">

<div class="title">

`array_fill` example

</div>

```
<?php
$a = array_fill(5, 6, 'banana');
print_r($a);
?>

    
```

    Array
    (
        [5] => banana
        [6] => banana
        [7] => banana
        [8] => banana
        [9] => banana
        [10] => banana
    )

        

</div>

<div id="function.array-fill.example.negative-start-index" class="example">

<div class="title">

`array_fill` example with a negative start index

</div>

```
<?php
$a = array_fill(-2, 4, 'pear');
print_r($a);
?>

    
```

    Array
    (
        [-2] => pear
        [-1] => pear
        [0] => pear
        [1] => pear
    )

        

    Array
    (
        [-2] => pear
        [0] => pear
        [1] => pear
        [2] => pear
    )

        

</div>

Note that index `-1` is not present prior to PHP 8.0.0.

# Notes

See also the [Arrays](#language.types.array) section of manual for a detailed explanation of negative keys.

# See Also

`array_fill_keys`, `str_repeat`, `range`
