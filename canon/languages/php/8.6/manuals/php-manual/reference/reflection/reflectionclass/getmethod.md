<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/getmethod.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::getMethod

Gets a

ReflectionMethod

for a class method

# Description

    ReflectionMethod ReflectionClass::getMethod(string $name)

Gets a `ReflectionMethod` for a class method.

# Parameters

`name`  
The method name to reflect.

# Return Values

A `ReflectionMethod`.

# Errors/Exceptions

A `ReflectionException` if the method does not exist.

# Examples

<div class="example">

<div class="title">

Basic usage of ReflectionClass::getMethod

</div>

```
<?php
$class = new ReflectionClass('ReflectionClass');
$method = $class->getMethod('getMethod');
var_dump($method);
?>

    
```

    object(ReflectionMethod)#2 (2) {
      ["name"]=>
      string(9) "getMethod"
      ["class"]=>
      string(15) "ReflectionClass"
    }

        

</div>

# See Also

ReflectionClass::getMethods
