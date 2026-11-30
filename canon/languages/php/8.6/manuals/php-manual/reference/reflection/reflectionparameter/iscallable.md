<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionparameter/iscallable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionParameter::isCallable

Returns whether parameter MUST be callable

See the example below for an alternative way to derive this information.

# Description

    bool ReflectionParameter::isCallable()

# Parameters

# Return Values

Returns `true` if the parameter is `callable`, `false` if it is not or `null` on failure.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | This function has been deprecated in favor of ReflectionParameter::getType instead. |

# Examples

<div class="example">

<div class="title">

PHP 8.0.0 equivalent

</div>

As of PHP 8.0.0, the following code will report if a type supports callables, including as part of a union.

```
<?php
function declaresCallable(ReflectionParameter $reflectionParameter): bool
{
    $reflectionType = $reflectionParameter->getType();

    if (!$reflectionType) return false;

    $types = $reflectionType instanceof ReflectionUnionType
        ? $reflectionType->getTypes()
        : [$reflectionType];

   return in_array('callable', array_map(fn(ReflectionNamedType $t) => $t->getName(), $types));
}
?>

   
```

</div>
