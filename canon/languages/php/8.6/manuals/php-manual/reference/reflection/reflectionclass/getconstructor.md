<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/getconstructor.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::getConstructor

Gets the constructor of the class

# Description

    ReflectionMethod ReflectionClass::getConstructor()

Gets the constructor of the reflected class.

# Parameters

# Return Values

A `ReflectionMethod` object reflecting the class' constructor, or `null` if the class has no constructor.

# Examples

<div class="example">

<div class="title">

Basic usage of ReflectionClass::getConstructor

</div>

```
<?php
$class = new ReflectionClass('ReflectionClass');
$constructor = $class->getConstructor();
var_dump($constructor);
?>

    
```

    object(ReflectionMethod)#2 (2) {
      ["name"]=>
      string(11) "__construct"
      ["class"]=>
      string(15) "ReflectionClass"
    }

        

</div>

# See Also

ReflectionClass::getName
