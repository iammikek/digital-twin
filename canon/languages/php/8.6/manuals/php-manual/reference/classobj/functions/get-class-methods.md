<!-- Source: PHP Documentation, php/doc-en, reference/classobj/functions/get-class-methods.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

get_class_methods

Gets the class methods' names

# Description

    array get_class_methods(object $object_or_class)

Gets the class methods names.

# Parameters

`object_or_class`  
The class name or an object instance

# Return Values

Returns an array of method names defined for the class specified by `object_or_class`.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | The `object_or_class` parameter now only accepts objects or valid class names. |

# Examples

<div class="example">

<div class="title">

`get_class_methods` example

</div>

```
<?php

class myclass {
    // constructor
    function __construct()
    {
        return(true);
    }

    // method 1
    function myfunc1()
    {
        return(true);
    }

    // method 2
    function myfunc2()
    {
        return(true);
    }
}

$class_methods = get_class_methods('myclass');
// or
$class_methods = get_class_methods(new myclass());

foreach ($class_methods as $method_name) {
    echo "$method_name\n";
}

?>

    
```

    __construct
    myfunc1
    myfunc2

        

</div>

# See Also

`get_class`, `get_class_vars`, `get_object_vars`
