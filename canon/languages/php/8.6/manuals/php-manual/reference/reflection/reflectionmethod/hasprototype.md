<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionmethod/hasprototype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionMethod::hasPrototype

Returns whether a method has a prototype

# Description

    bool ReflectionMethod::hasPrototype()

Returns whether a method has a prototype.

# Parameters

# Return Values

Returns `true` if the method has a prototype, otherwise `false`.

# Examples

<div class="example">

<div class="title">

ReflectionMethod::hasPrototype example

</div>

```
<?php

class Hello
{
    public function sayHelloTo($name)
    {
        return 'Hello '.$name;
    }
}

class HelloWorld extends Hello
{
    public function sayHelloTo($name)
    {
        return 'Hello world: '.$name;
    }
}
$reflectionMethod = new ReflectionMethod('HelloWorld', 'sayHelloTo');
var_dump($reflectionMethod->hasPrototype());
?>

    
```

    bool(true)

        

</div>

# See Also

ReflectionMethod::getPrototype
