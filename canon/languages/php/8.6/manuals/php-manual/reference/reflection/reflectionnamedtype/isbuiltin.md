<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionnamedtype/isbuiltin.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionNamedType::isBuiltin

Checks if it is a built-in type

# Description

    bool ReflectionNamedType::isBuiltin()

Checks if the type is a built-in type in PHP. A built-in type is any type that is not a class, interface, or trait.

# Parameters

# Return Values

`true` if it's a built-in type, otherwise `false`

# Examples

<div class="example">

<div class="title">

ReflectionNamedType::isBuiltin example

</div>

```
<?php
class SomeClass {}

function someFunction(string $param, SomeClass $param2, stdClass $param3) {}

$reflectionFunc = new ReflectionFunction('someFunction');
$reflectionParams = $reflectionFunc->getParameters();

var_dump($reflectionParams[0]->getType()->isBuiltin());
var_dump($reflectionParams[1]->getType()->isBuiltin());
var_dump($reflectionParams[2]->getType()->isBuiltin());

    
```

    bool(true)
    bool(false)
    bool(false)

        

</div>

Note that the ReflectionNamedType::isBuiltin method does not distinguish between internal and custom classes. To make this distinction, the ReflectionClass::isInternal method should be used on the returned class name.

# See Also

ReflectionType::allowsNull, ReflectionType::\_\_toString, ReflectionClass::isInternal, ReflectionParameter::getType
