<!-- Source: PHP Documentation, php/doc-en, reference/var/functions/is-object.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

is_object

Finds whether a variable is an object

# Description

    bool is_object(mixed $value)

Finds whether the given variable is an object.

# Parameters

`value`  
The variable being evaluated.

# Return Values

Returns `true` if `value` is an `object`, `false` otherwise.

# Changelog

| Version | Description |
|----|----|
| 7.2.0 | `is_object` now returns `true` for unserialized objects without a class definition (class of `__PHP_Incomplete_Class`). Previously `false` was returned. |

# Examples

<div class="example">

<div class="title">

`is_object` example

</div>

```
<?php
// Declare a simple function to return an 
// array from our object
function get_students($obj)
{
    if (!is_object($obj)) {
        return false;
    }

    return $obj->students;
}

// Declare a new class instance and fill up 
// some values
$obj = new stdClass();
$obj->students = array('Kalle', 'Ross', 'Felipe');

var_dump(get_students(null));
var_dump(get_students($obj));
?>

    
```

</div>

# See Also

`is_bool`, `is_int`, `is_float`, `is_string`, `is_array`
