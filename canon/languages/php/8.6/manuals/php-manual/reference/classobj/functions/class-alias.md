<!-- Source: PHP Documentation, php/doc-en, reference/classobj/functions/class-alias.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

class_alias

Creates an alias for a class

# Description

    bool class_alias(string $class, string $alias, [bool $autoload = true])

Creates an alias named `alias` based on the user defined class `class`. The aliased class is exactly the same as the original class.

The class alias cannot be any of the PHP [reserved words](#reserved.other-reserved-words).

> [!NOTE]
> As of PHP 8.3.0, `class_alias` also supports creating an alias of a PHP internal class.

# Parameters

`class`  
The original class.

`alias`  
The alias name for the class.

`autoload`  
Whether to [autoload](#language.oop5.autoload) if the original class is not found.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | `class_alias` now supports creating an alias of an internal class. |

# Examples

<div class="example">

<div class="title">

`class_alias` example

</div>

```
<?php

class Foo { }

class_alias('Foo', 'Bar');

$a = new Foo;
$b = new Bar;

// the objects are the same
var_dump($a == $b, $a === $b);
var_dump($a instanceof $b);

// the classes are the same
var_dump($a instanceof Foo);
var_dump($a instanceof Bar);

var_dump($b instanceof Foo);
var_dump($b instanceof Bar);

?>

    
```

    bool(true)
    bool(false)
    bool(true)
    bool(true)
    bool(true)
    bool(true)
    bool(true)

        

</div>

# Notes

> [!NOTE]
> Class names are case-insensitive in PHP, and this is reflected in this function. Aliases created by `class_alias` are declared in lowercase. This means that for a class `MyClass`, the `class_alias('MyClass', 'MyClassAlias')` call will declare a new class alias named `myclassalias`.

# See Also

`get_parent_class`, `is_subclass_of`
