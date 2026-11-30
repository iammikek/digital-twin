<!-- Source: PHP Documentation, php/doc-en, reference/classobj/functions/interface-exists.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

interface_exists

Checks if the interface has been defined

# Description

    bool interface_exists(string $interface, [bool $autoload = true])

Checks if the given interface has been defined.

# Parameters

`interface`  
The interface name

`autoload`  
Whether to [autoload](#language.oop5.autoload) if not already loaded.

# Return Values

Returns `true` if the interface given by `interface` has been defined, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`interface_exists` example

</div>

```
<?php
// Check the interface exists before trying to use it
if (interface_exists('MyInterface')) {
    class MyClass implements MyInterface
    {
        // Methods
    }
}

?>

    
```

</div>

# See Also

`get_declared_interfaces`, `class_implements`, `class_exists`, `enum_exists`
