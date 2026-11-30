<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/reset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

reset

Set the internal pointer of an array to its first element

# Description

    mixed reset(array $array)

`reset` rewinds `array`'s internal pointer to the first element and returns the value of the first array element.

# Parameters

`array`  
The input array.

# Return Values

Returns the value of the first array element, or `false` if the array is empty.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`reset` example

</div>

```
<?php

$array = array('step one', 'step two', 'step three', 'step four');

// by default, the pointer is on the first element
echo current($array) . "<br />\n"; // "step one"

// skip two steps
next($array);
next($array);
echo current($array) . "<br />\n"; // "step three"

// reset pointer, start again on step one
reset($array);
echo current($array) . "<br />\n"; // "step one"

?>

    
```

</div>

# Notes

> [!NOTE]
> The return value for an empty array is indistinguishable from the return value in case of an array which has a `bool` `false` first element. To properly check the value of the first element of an array which may contain `false` elements, first check the `count` of the array, or check that `key` is not `null`, after calling `reset`.

# See Also

`current`, `each`, `end`, `next`, `prev`, `array_key_first`
