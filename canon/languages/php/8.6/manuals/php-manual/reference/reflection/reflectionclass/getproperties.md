<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/getproperties.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::getProperties

Gets properties

# Description

    array ReflectionClass::getProperties([int $filter = null])

Retrieves reflected properties.

# Parameters

`filter`  
The optional filter, for filtering desired property types. It's configured using the [ReflectionProperty constants](#reflectionproperty.constants.modifiers), and defaults to all property types.

# Return Values

An array of `ReflectionProperty` objects.

# Changelog

| Version | Description               |
|---------|---------------------------|
| 7.2.0   | `filter` is nullable now. |

# Examples

<div id="reflectionclass.getproperties.example.filter" class="example">

<div class="title">

`ReflectionClass::getProperties` filtering example

</div>

This example demonstrates usage of the optional `filter` parameter, where it essentially skips private properties.

```
<?php
class Foo {
    public    $foo  = 1;
    protected $bar  = 2;
    private   $baz  = 3;
}

$foo = new Foo();

$reflect = new ReflectionClass($foo);
$props   = $reflect->getProperties(ReflectionProperty::IS_PUBLIC | ReflectionProperty::IS_PROTECTED);

foreach ($props as $prop) {
    print $prop->getName() . "\n";
}

var_dump($props);

?>

   
```

    foo
    bar
    array(2) {
      [0]=>
      object(ReflectionProperty)#3 (2) {
        ["name"]=>
        string(3) "foo"
        ["class"]=>
        string(3) "Foo"
      }
      [1]=>
      object(ReflectionProperty)#4 (2) {
        ["name"]=>
        string(3) "bar"
        ["class"]=>
        string(3) "Foo"
      }
    }

       

</div>

# See Also

ReflectionClass::getProperty, `ReflectionProperty`, [ReflectionProperty modifier constants](#reflectionproperty.constants.modifiers)
