<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/array-change-key-case.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

array_change_key_case

Changes the case of all keys in an array

# Description

    array array_change_key_case(array $array, [int $case = CASE_LOWER])

Returns an array with all keys from `array` lowercased or uppercased. Numbered indices are left as is.

# Parameters

`array`  
The array to work on

`case`  
Either `CASE_UPPER` or `CASE_LOWER` (default)

# Return Values

Returns an array with its keys lower or uppercased.

# Examples

<div id="function.array-change-key-case.example-1" class="example">

<div class="title">

`array_change_key_case` example

</div>

```
<?php
$input_array = array("FirSt" => 1, "SecOnd" => 4);
print_r(array_change_key_case($input_array, CASE_UPPER));
?>

    
```

    Array
    (
        [FIRST] => 1
        [SECOND] => 4
    )

        

</div>

# Notes

> [!NOTE]
> If an array has indices that will be the same once run through this function (e.g. "`keY`" and "`kEY`"), the value that is later in the array will override other indices.
