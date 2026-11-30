<!-- Source: PHP Documentation, php/doc-en, reference/uopz/functions/uopz-compose.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uopz_compose

Compose a class

# Description

    void uopz_compose(string $name, array $classes, [array $methods], [array $properties], [int $flags])

Creates a new class of the given name that implements, extends, or uses all of the provided classes

# Parameters

`name`  
A legal class name

`classes`  
An array of class, interface and trait names

`methods`  
An associative array of methods, values are either closures or \[modifiers =\> closure\]

`properties`  
An associative array of properties, keys are names, values are modifiers

`flags`  
Entry type, by default ZEND_ACC_CLASS

# Return Values

# Examples

<div class="example">

<div class="title">

`uopz_compose` example

</div>

```
<?php
class myClass {}
trait myTrait {}
interface myInterface {}

uopz_compose(
    Composed::class, [
        myClass::class,
        myTrait::class,
        myInterface::class
    ], [
    "__construct" => function() {
        /* ... */
    }
]);

var_dump(
 class_uses(Composed::class),
 class_parents(Composed::class),
 class_implements(Composed::class));
?>

   
```

    array(1) {
      ["myTrait"]=>
      string(7) "myTrait"
    }
    array(1) {
      ["myClass"]=>
      string(7) "myClass"
    }
    array(1) {
      ["myInterface"]=>
      string(11) "myInterface"
    }

       

</div>
