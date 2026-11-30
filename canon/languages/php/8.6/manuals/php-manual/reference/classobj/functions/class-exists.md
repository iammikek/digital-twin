<!-- Source: PHP Documentation, php/doc-en, reference/classobj/functions/class-exists.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

class_exists

Checks if the class has been defined

# Description

    bool class_exists(string $class, [bool $autoload = true])

This function checks whether or not the given class has been defined.

# Parameters

`class`  
The class name. The name is matched in a case-insensitive manner.

`autoload`  
Whether to [autoload](#language.oop5.autoload) if not already loaded.

# Return Values

Returns `true` if `class` is a defined class, `false` otherwise.

# Errors/Exceptions

If `autoload` is `true` and the autoloaded class declaration needs a parent class, an interface or a trait that cannot be found, even after autoloading, an Error is thrown instead of returning `false`.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | A missing trait now throws an Error instead of raising a fatal `E_ERROR`. |

# Examples

<div class="example">

<div class="title">

`class_exists` example

</div>

```
<?php
// Check that the class exists before trying to use it
if (class_exists('MyClass')) {
    $myclass = new MyClass();
}

?>

    
```

</div>

<div class="example">

<div class="title">

`autoload` parameter example

</div>

```
<?php
spl_autoload_register(function ($class_name) {
    include $class_name . '.php';

    // Check to see whether the include declared the class
    if (!class_exists($class_name, false)) {
        throw new LogicException("Unable to load class: $class_name");
    }
});

if (class_exists(MyClass::class)) {
    $myclass = new MyClass();
}

?>

    
```

</div>

# See Also

`function_exists`, `enum_exists`, `interface_exists`, `get_declared_classes`
