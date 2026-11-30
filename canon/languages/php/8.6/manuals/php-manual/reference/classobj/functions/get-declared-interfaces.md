<!-- Source: PHP Documentation, php/doc-en, reference/classobj/functions/get-declared-interfaces.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

get_declared_interfaces

Returns an array of all declared interfaces

# Description

    array get_declared_interfaces()

Gets the declared interfaces.

# Parameters

# Return Values

Returns an array of the names of the declared interfaces in the current script.

# Examples

<div class="example">

<div class="title">

`get_declared_interfaces` example

</div>

```
<?php
print_r(get_declared_interfaces());
?>

    
```

    Array
    (
        [0] => Traversable
        [1] => IteratorAggregate
        [2] => Iterator
        [3] => ArrayAccess
        [4] => reflector
        [5] => RecursiveIterator
        [6] => SeekableIterator
    )

        

</div>

# See Also

`interface_exists`, `get_declared_classes`, `class_implements`
