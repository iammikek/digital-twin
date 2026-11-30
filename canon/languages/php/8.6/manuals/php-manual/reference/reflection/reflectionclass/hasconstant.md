<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/hasconstant.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::hasConstant

Checks if constant is defined

# Description

    bool ReflectionClass::hasConstant(string $name)

Checks whether the class has a specific constant defined or not.

# Parameters

`name`  
The name of the constant being checked for.

# Return Values

`true` if the constant is defined, otherwise `false`.

# Examples

<div class="example">

<div class="title">

ReflectionClass::hasConstant example

</div>

```
<?php
class Foo {
    const c1 = 1;
}

$class = new ReflectionClass("Foo");

var_dump($class->hasConstant("c1"));
var_dump($class->hasConstant("c2"));
?>

    
```

    bool(true)
    bool(false)

        

</div>

# See Also

ReflectionClass::hasMethod, ReflectionClass::hasProperty
