<!-- Source: PHP Documentation, php/doc-en, reference/spl/functions/class-implements.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

class_implements

Return the interfaces which are implemented by the given class or interface

# Description

    array class_implements(object $object_or_class, [bool $autoload = true])

This function returns an array with the names of the interfaces that the given `object_or_class` and its parents implement.

# Parameters

`object_or_class`  
An object (class instance) or a string (class or interface name).

`autoload`  
Whether to [autoload](#language.oop5.autoload) if not already loaded.

# Return Values

An array on success, or `false` when the given class doesn't exist.

# Examples

<div class="example">

<div class="title">

`class_implements` example

</div>

```
<?php

interface foo { }
class bar implements foo {}

print_r(class_implements(new bar));

// you may also specify the parameter as a string
print_r(class_implements('bar'));

spl_autoload_register();

// use autoloading to load the 'not_loaded' class
print_r(class_implements('not_loaded', true));

?>

    
```

    Array
    (
        [foo] => foo
    )
    Array
    (
        [foo] => foo
    )
    Array
    (
        [interface_of_not_loaded] => interface_of_not_loaded
    )

        

</div>

# Notes

> [!NOTE]
> To check that an object implements an interface, [`instanceof`](#language.operators.type) or the `is_a` function should be used instead.

# See Also

`class_parents`, `get_declared_interfaces`, `is_a`, [`instanceof`](#language.operators.type)
