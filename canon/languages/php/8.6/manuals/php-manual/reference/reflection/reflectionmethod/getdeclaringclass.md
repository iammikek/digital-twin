<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionmethod/getdeclaringclass.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionMethod::getDeclaringClass

Gets declaring class for the reflected method

# Description

    ReflectionClass ReflectionMethod::getDeclaringClass()

Gets the declaring class for the reflected method.

# Parameters

# Return Values

A `ReflectionClass` object of the class that the reflected method is part of.

# Examples

<div class="example">

<div class="title">

ReflectionMethod::getDeclaringClass example

</div>

```
<?php
class HelloWorld {

    protected function sayHelloTo($name) {
        return 'Hello ' . $name;
    }

}

$reflectionMethod = new ReflectionMethod(new HelloWorld(), 'sayHelloTo');
var_dump($reflectionMethod->getDeclaringClass());
?>

    
```

    object(ReflectionClass)#2 (1) {
      ["name"]=>
      string(10) "HelloWorld"
    }

        

</div>

# See Also

ReflectionMethod::isAbstract
