<!-- Source: PHP Documentation, php/doc-en, reference/var/functions/is-string.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

is_string

Find whether the type of a variable is string

# Description

    bool is_string(mixed $value)

Finds whether the type of the given variable is string.

# Parameters

`value`  
The variable being evaluated.

# Return Values

Returns `true` if `value` is of type `string`, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`is_string` example

</div>

```
<?php
$values = array(false, true, null, 'abc', '23', 23, '23.5', 23.5, '', ' ', '0', 0);
foreach ($values as $value) {
    echo "is_string(";
    var_export($value);
    echo ") = ";
    echo var_dump(is_string($value));
}
?>

    
```

    is_string(false) = bool(false)
    is_string(true) = bool(false)
    is_string(NULL) = bool(false)
    is_string('abc') = bool(true)
    is_string('23') = bool(true)
    is_string(23) = bool(false)
    is_string('23.5') = bool(true)
    is_string(23.5) = bool(false)
    is_string('') = bool(true)
    is_string(' ') = bool(true)
    is_string('0') = bool(true)
    is_string(0) = bool(false)


        

</div>

# See Also

`is_float`, `is_int`, `is_bool`, `is_object`, `is_array`
