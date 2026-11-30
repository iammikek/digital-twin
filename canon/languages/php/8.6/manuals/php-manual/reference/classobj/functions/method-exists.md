<!-- Source: PHP Documentation, php/doc-en, reference/classobj/functions/method-exists.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

method_exists

Checks if the class method exists

# Description

    bool method_exists(object $object_or_class, string $method)

Checks if the class method exists in the given `object_or_class`.

# Parameters

`object_or_class`  
An object instance or a class name

`method`  
The method name

# Return Values

Returns `true` if the method given by `method` has been defined for the given `object_or_class`, `false` otherwise.

# Changelog

| Version | Description |
|----|----|
| 7.4.0 | Class checks against inherited private methods now return `false`. |

# Examples

<div class="example">

<div class="title">

`method_exists` example

</div>

```
<?php
$directory = new Directory('.');
var_dump(method_exists($directory,'read'));
?>

    
```

    bool(true)

        

</div>

<div class="example">

<div class="title">

Static `method_exists` example

</div>

```
<?php
var_dump(method_exists('Directory','read'));
?>

    
```

    bool(true)

        

</div>

# Notes

> [!NOTE]
> The `method_exists` function cannot detect methods that are magically accessible using the [`__call`](#language.oop5.overloading.methods) magic method.

# See Also

`function_exists`, `is_callable`, `class_exists`
