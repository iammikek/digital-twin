<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/array-fill-keys.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

array_fill_keys

Fill an array with values, specifying keys

# Description

    array array_fill_keys(array $keys, mixed $value)

Fills an array with the value of the `value` parameter, using the values of the `keys` array as keys.

# Parameters

`keys`  
Array of values that will be used as keys. Illegal values for key will be converted to `string`.

`value`  
Value to use for filling

# Return Values

Returns the filled array

# Examples

<div class="example">

<div class="title">

`array_fill_keys` example

</div>

```
<?php
$keys = array('foo', 5, 10, 'bar');
$a = array_fill_keys($keys, 'banana');
print_r($a);
?>

    
```

    Array
    (
        [foo] => banana
        [5] => banana
        [10] => banana
        [bar] => banana
    )

        

</div>

# See Also

`array_fill`, `array_combine`
