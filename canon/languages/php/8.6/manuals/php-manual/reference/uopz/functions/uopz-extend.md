<!-- Source: PHP Documentation, php/doc-en, reference/uopz/functions/uopz-extend.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uopz_extend

Extend a class at runtime

# Description

    bool uopz_extend(string $class, string $parent)

Makes `class` extend `parent`

# Parameters

`class`  
The name of the class to extend

`parent`  
The name of the class to inherit

# Return Values

# Errors/Exceptions

As of PHP 7.4.0, `uopz_extend` throws a `RuntimeException`, if [OPcache](#book.opcache) is enabled, and the class entry of either `class` or `parent` (if it is a trait) is immutable.

# Examples

<div class="example">

<div class="title">

`uopz_extend` example

</div>

```
<?php
class A {}
class B {}

uopz_extend(A::class, B::class);

var_dump(class_parents(A::class));
?>

   
```

    array(1) {
      ["B"]=>
      string(1) "B"
    }

       

</div>
