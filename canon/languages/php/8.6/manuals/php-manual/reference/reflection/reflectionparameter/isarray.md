<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionparameter/isarray.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionParameter::isArray

Checks if parameter expects an array

See the example below for an alternative way to derive this information.

# Description

    bool ReflectionParameter::isArray()

Checks if the parameter expects an array.

# Parameters

# Return Values

`true` if an `array` is expected, `false` otherwise.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | This function has been deprecated in favor of ReflectionParameter::getType instead. |

# Examples

<div class="example">

<div class="title">

PHP 8.0.0 equivalent

</div>

As of PHP 8.0.0, the following code will report if a type declares arrays, including as part of a union.

```
<?php
function declaresArray(ReflectionParameter $reflectionParameter): bool
{
    $reflectionType = $reflectionParameter->getType();

    if (!$reflectionType) return false;

    $types = $reflectionType instanceof ReflectionUnionType
        ? $reflectionType->getTypes()
        : [$reflectionType];

   return in_array('array', array_map(fn(ReflectionNamedType $t) => $t->getName(), $types));
}
?>

    
```

</div>

# See Also

ReflectionParameter::isOptional
