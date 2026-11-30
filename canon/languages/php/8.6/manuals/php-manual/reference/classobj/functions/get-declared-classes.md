<!-- Source: PHP Documentation, php/doc-en, reference/classobj/functions/get-declared-classes.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

get_declared_classes

Returns an array with the name of the defined classes

# Description

    array get_declared_classes()

Gets the declared classes.

# Parameters

# Return Values

Returns an array of the names of the declared classes in the current script.

> [!NOTE]
> Note that depending on what extensions you have compiled or loaded into PHP, additional classes could be present. This means that you will not be able to define your own classes using these names. There is a list of predefined classes in the [Predefined Classes](#reserved.classes) section of the appendices.

# Changelog

| Version | Description |
|----|----|
| 7.4.0 | Previously `get_declared_classes` always returned parent classes before child classes. This is no longer the case. No particular order is guaranteed for the `get_declared_classes` return value. |

# Examples

<div class="example">

<div class="title">

`get_declared_classes` example

</div>

```
<?php
print_r(get_declared_classes());
?>

    
```

    Array
    (
        [0] => stdClass
        [1] => __PHP_Incomplete_Class
        [2] => Directory
    )

        

</div>

# See Also

`class_exists`, `get_declared_interfaces`, `get_defined_functions`
