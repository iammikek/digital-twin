<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/array-reverse.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

array_reverse

Return an array with elements in reverse order

# Description

    array array_reverse(array $array, [bool $preserve_keys = false])

Takes an input `array` and returns a new array with the order of the elements reversed.

# Parameters

`array`  
The input array.

`preserve_keys`  
If set to `true` numeric keys are preserved. Non-numeric keys are not affected by this setting and will always be preserved.

# Return Values

Returns the reversed array.

# Examples

<div class="example">

<div class="title">

`array_reverse` example

</div>

```
<?php
$input  = array("php", 4.0, array("green", "red"));
$reversed = array_reverse($input);
$preserved = array_reverse($input, true);

print_r($input);
print_r($reversed);
print_r($preserved);
?>

    
```

```
Array
(
    [0] => php
    [1] => 4
    [2] => Array
        (
            [0] => green
            [1] => red
        )

)
Array
(
    [0] => Array
        (
            [0] => green
            [1] => red
        )

    [1] => 4
    [2] => php
)
Array
(
    [2] => Array
        (
            [0] => green
            [1] => red
        )

    [1] => 4
    [0] => php
)

    
```

</div>

# See Also

`array_flip`
