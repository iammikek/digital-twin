<!-- Source: PHP Documentation, php/doc-en, reference/var/functions/is-array.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

is_array

Finds whether a variable is an array

# Description

    bool is_array(mixed $value)

Finds whether the given variable is an array.

# Parameters

`value`  
The variable being evaluated.

# Return Values

Returns `true` if `value` is an `array`, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Check that variable is an array

</div>

```
<?php
$yes = array('this', 'is', 'an array');

echo is_array($yes) ? 'Array' : 'not an Array';
echo "\n";

$no = 'this is a string';

echo is_array($no) ? 'Array' : 'not an Array';
?>

    
```

    Array
    not an Array

        

</div>

# See Also

`array_is_list`, `is_float`, `is_int`, `is_string`, `is_object`
