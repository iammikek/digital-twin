<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionparameter/getclass.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionParameter::getClass

Get a

ReflectionClass

object for the parameter being reflected or

null

# Description

    ReflectionClass ReflectionParameter::getClass()

Gets a `ReflectionClass` object for the parameter being reflected or `null`.

As of PHP 8.0.0 this function is deprecated and not recommended. Instead, use ReflectionParameter::getType to get the `ReflectionType` of the parameter, then interrogate that object to determine the parameter type.

# Parameters

# Return Values

A `ReflectionClass` object, or `null` if no type is declared, or the declared type is not a class or interface.

# Examples

<div class="example">

<div class="title">

Using the `ReflectionParameter` class

</div>

```
<?php
function foo(Exception $a) { }

$functionReflection = new ReflectionFunction('foo');
$parameters = $functionReflection->getParameters();
$aParameter = $parameters[0];

echo $aParameter->getClass()->name;
?>

    
```

</div>

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | This function has been deprecated in favor of ReflectionParameter::getType instead. |

# See Also

ReflectionParameter::getDeclaringClass
