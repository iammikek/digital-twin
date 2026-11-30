<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/array-pop.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

array_pop

Pop the element off the end of array

# Description

    mixed array_pop(array $array)

`array_pop` pops and returns the value of the last element of `array`, shortening the `array` by one element.

# Parameters

`array`  
The array to get the value from.

# Return Values

Returns the value of the last element of `array`. If `array` is empty, `null` will be returned.

# Examples

<div class="example">

<div class="title">

`array_pop` example

</div>

```
<?php
$stack = array("orange", "banana", "apple", "raspberry");
$fruit = array_pop($stack);
print_r($stack);
?>

    
```

After this, `$stack` will have only 3 elements:

```
Array
(
    [0] => orange
    [1] => banana
    [2] => apple
)

    
```

and `raspberry` will be assigned to `$fruit`.

</div>

# See Also

`array_push`, `array_shift`, `array_unshift`
