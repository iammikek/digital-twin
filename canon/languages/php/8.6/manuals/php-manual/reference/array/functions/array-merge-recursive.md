<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/array-merge-recursive.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

array_merge_recursive

Merge one or more arrays recursively

# Description

    array array_merge_recursive(array $arrays)

`array_merge_recursive` merges the elements of one or more arrays together so that the values of one are appended to the end of the previous one. It returns the resulting array.

If the input arrays have the same string keys, then the values for these keys are merged together into an array, and this is done recursively, so that if one of the values is an array itself, the function will merge it with a corresponding entry in another array too. If, however, the arrays have the same numeric key, the later value will not overwrite the original value, but will be appended.

# Parameters

`arrays`  
Variable list of arrays to recursively merge.

# Return Values

An array of values resulted from merging the arguments together. If called without any arguments, returns an empty `array`.

# Errors/Exceptions

As of PHP 8.0.0, a TypeError is thrown if any argument is not an array. Prior to PHP 8.0.0, an `E_WARNING` was emitted and `null` was returned instead.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Now throws a TypeError if any argument is not an array. Previously, an `E_WARNING` was raised and `null` was returned. |
| 7.4.0 | This function can now be called without any parameter. Formerly, at least one parameter has been required. |

# Examples

<div class="example">

<div class="title">

`array_merge_recursive` example

</div>

```
<?php
$ar1 = array("color" => array("favorite" => "red"), 5);
$ar2 = array(10, "color" => array("favorite" => "green", "blue"));
$result = array_merge_recursive($ar1, $ar2);
print_r($result);
?>

    
```

```
Array
(
    [color] => Array
        (
            [favorite] => Array
                (
                    [0] => red
                    [1] => green
                )

            [0] => blue
        )

    [0] => 5
    [1] => 10
)

    
```

</div>

# See Also

`array_merge`, `array_replace_recursive`
