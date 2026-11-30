<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/end.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

end

Set the internal pointer of an array to its last element

# Description

    mixed end(array $array)

`end` advances `array`'s internal pointer to the last element, and returns its value.

# Parameters

`array`  
The array. This array is passed by reference because it is modified by the function. This means you must pass it a real variable and not a function returning an array because only actual variables may be passed by reference.

# Return Values

Returns the value of the last element or `false` for empty array.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`end` example

</div>

```
<?php

$fruits = array('apple', 'banana', 'cranberry');
echo end($fruits); // cranberry

?>

    
```

</div>

# See Also

`current`, `each`, `prev`, `reset`, `next`, `array_key_last`
