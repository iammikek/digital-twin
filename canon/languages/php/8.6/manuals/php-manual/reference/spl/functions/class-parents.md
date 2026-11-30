<!-- Source: PHP Documentation, php/doc-en, reference/spl/functions/class-parents.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

class_parents

Return the parent classes of the given class

# Description

    array class_parents(object $object_or_class, [bool $autoload = true])

This function returns an array with the name of the parent classes of the given `object_or_class`.

# Parameters

`object_or_class`  
An object (class instance) or a string (class name).

`autoload`  
Whether to [autoload](#language.oop5.autoload) if not already loaded.

# Return Values

An array on success, or `false` when the given class doesn't exist.

# Examples

<div class="example">

<div class="title">

`class_parents` example

</div>

```
<?php

class foo { }
class bar extends foo {}

print_r(class_parents(new bar));

// you may also specify the parameter as a string
print_r(class_parents('bar'));

spl_autoload_register();

// use autoloading to load the 'not_loaded' class
print_r(class_parents('not_loaded', true));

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
        [parent_of_not_loaded] => parent_of_not_loaded
    )

        

</div>

# Notes

> [!NOTE]
> To check that an object extends a class, [`instanceof`](#language.operators.type) or the `is_a` function should be used instead.

# See Also

`class_implements`, `is_a`, [`instanceof`](#language.operators.type)
