<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/getproperty.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::getProperty

Gets a

ReflectionProperty

for a class's property

# Description

    ReflectionProperty ReflectionClass::getProperty(string $name)

Gets a `ReflectionProperty` for a class's property.

# Parameters

`name`  
The property name.

# Return Values

A `ReflectionProperty`.

# Examples

<div class="example">

<div class="title">

Basic usage of ReflectionClass::getProperty

</div>

```
<?php
$class = new ReflectionClass('ReflectionClass');
$property = $class->getProperty('name');
var_dump($property);
?>

    
```

    object(ReflectionProperty)#2 (2) {
      ["name"]=>
      string(4) "name"
      ["class"]=>
      string(15) "ReflectionClass"
    }

        

</div>

# See Also

ReflectionClass::getProperties
