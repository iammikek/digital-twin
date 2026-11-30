<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionuniontype/gettypes.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionUnionType::getTypes

Returns the types included in the union type

# Description

    array ReflectionUnionType::getTypes()

Returns the reflections of types included in the union type.

# Parameters

# Return Values

An array of `ReflectionType` objects.

# Examples

<div class="example">

<div class="title">

ReflectionUnionType::getTypes example

</div>

```
<?php
function someFunction(int|float $number) {}

$reflectionFunc = new ReflectionFunction('someFunction');
$reflectionParam = $reflectionFunc->getParameters()[0];

var_dump($reflectionParam->getType()->getTypes());

    
```

    array(2) {
        [0] =>
        class ReflectionNamedType#4(0) {
        }
        [1] =>
        class ReflectionNamedType#5(0) {
        }
    }

        

</div>

# See Also

ReflectionType::allowsNull, ReflectionParameter::getType
