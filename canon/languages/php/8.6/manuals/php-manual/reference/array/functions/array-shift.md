<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/array-shift.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

array_shift

Shift an element off the beginning of array

# Description

    mixed array_shift(array $array)

`array_shift` shifts the first value of the `array` off and returns it, shortening the `array` by one element and moving everything down. All numerical array keys will be modified to start counting from zero while literal keys won't be affected.

# Parameters

`array`  
The input array.

# Return Values

Returns the shifted value, or `null` if `array` is empty or is not an array.

# Examples

<div class="example">

<div class="title">

`array_shift` example

</div>

```
<?php
$stack = array("orange", "banana", "apple", "raspberry");
$fruit = array_shift($stack);
print_r($stack);
?>

    
```

```
Array
(
    [0] => banana
    [1] => apple
    [2] => raspberry
)

    
```

and `orange` will be assigned to `$fruit`.

</div>

# See Also

`array_unshift`, `array_push`, `array_pop`
