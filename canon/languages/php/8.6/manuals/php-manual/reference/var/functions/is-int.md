<!-- Source: PHP Documentation, php/doc-en, reference/var/functions/is-int.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

is_int

Find whether the type of a variable is integer

# Description

    bool is_int(mixed $value)

Finds whether the type of the given variable is integer.

> [!NOTE]
> To test if a variable is a number or a numeric string (such as form input, which is always a string), you must use `is_numeric`.

# Parameters

`value`  
The variable being evaluated.

# Return Values

Returns `true` if `value` is an `int`, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`is_int` example

</div>

```
<?php
$values = array(23, "23", 23.5, "23.5", null, true, false);
foreach ($values as $value) {
    echo "is_int(";
    var_export($value);
    echo ") = ";
    var_dump(is_int($value));
}
?>

    
```

    is_int(23) = bool(true)
    is_int('23') = bool(false)
    is_int(23.5) = bool(false)
    is_int('23.5') = bool(false)
    is_int(NULL) = bool(false)
    is_int(true) = bool(false)
    is_int(false) = bool(false)


        

</div>

# See Also

`is_bool`, `is_float`, `is_numeric`, `is_string`, `is_array`, `is_object`
