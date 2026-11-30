<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionmethod/getprototype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionMethod::getPrototype

Gets the method prototype (if there is one)

# Description

    ReflectionMethod ReflectionMethod::getPrototype()

Returns the methods prototype.

# Parameters

# Return Values

A `ReflectionMethod` instance of the method prototype.

# Errors/Exceptions

A `ReflectionException` exception is thrown if the method does not have a prototype.

# Examples

<div class="example">

<div class="title">

ReflectionMethod::getPrototype example

</div>

```
<?php
class Hello {

    public function sayHelloTo($name) {
        return 'Hello ' . $name;
    }

}
class HelloWorld extends Hello {

    public function sayHelloTo($name) {
        return 'Hello world: ' . $name;
    }

}

$reflectionMethod = new ReflectionMethod('HelloWorld', 'sayHelloTo');
var_dump($reflectionMethod->getPrototype());
?>

    
```

    object(ReflectionMethod)#2 (2) {
      ["name"]=>
      string(10) "sayHelloTo"
      ["class"]=>
      string(5) "Hello"
    }

        

</div>

# See Also

ReflectionMethod::getModifiers, ReflectionMethod::hasPrototype
