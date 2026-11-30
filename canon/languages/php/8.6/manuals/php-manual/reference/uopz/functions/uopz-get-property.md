<!-- Source: PHP Documentation, php/doc-en, reference/uopz/functions/uopz-get-property.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uopz_get_property

Gets value of class or instance property

# Description

    mixed uopz_get_property(string $class, string $property)

    mixed uopz_get_property(object $instance, string $property)

Gets the value of a static class property, if `class` is given, or the value of an instance property, if `instance` is given.

# Parameters

`class`  
The name of the class.

`instance`  
The object instance.

`property`  
The name of the property.

# Return Values

Returns the value of the class or instance property, or `null` if the property is not defined.

# Examples

<div id="uopz-get-property.example.basic" class="example">

<div class="title">

Basic `uopz_get_property` Usage

</div>

```
<?php
class Foo {
    private static $staticBar = 10;
    private $bar = 100;
}
$foo = new Foo;
var_dump(uopz_get_property('Foo', 'staticBar'));
var_dump(uopz_get_property($foo, 'bar'));
?>

   
```

    int(10)
    int(100)

       

</div>

# See Also

uopz_set_property
