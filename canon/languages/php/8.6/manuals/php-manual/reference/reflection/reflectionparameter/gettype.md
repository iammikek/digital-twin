<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionparameter/gettype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionParameter::getType

Gets a parameter's type

# Description

    ReflectionType ReflectionParameter::getType()

Gets the associated type of a parameter.

# Parameters

# Return Values

Returns a `ReflectionType` object if a parameter type is specified, `null` otherwise.

# Examples

<div class="example">

<div class="title">

ReflectionParameter::getType Usage as of PHP 7.1.0

</div>

As of PHP 7.1.0, ReflectionType::\_\_toString is deprecated, and ReflectionParameter::getType *may* return an instance of `ReflectionNamedType`. To get the name of the parameter type, ReflectionNamedType is available in this case.

```
<?php
function someFunction(int $param, $param2) {}

$reflectionFunc = new ReflectionFunction('someFunction');
$reflectionParams = $reflectionFunc->getParameters();
$reflectionType1 = $reflectionParams[0]->getType();
$reflectionType2 = $reflectionParams[1]->getType();

assert($reflectionType1 instanceof ReflectionNamedType);
echo $reflectionType1->getName(), PHP_EOL;
var_dump($reflectionType2);
?>

    
```

    int
    NULL

        

</div>

<div class="example">

<div class="title">

ReflectionParameter::getType Usage before PHP 7.1.0

</div>

```
<?php
function someFunction(int $param, $param2) {}

$reflectionFunc = new ReflectionFunction('someFunction');
$reflectionParams = $reflectionFunc->getParameters();
$reflectionType1 = $reflectionParams[0]->getType();
$reflectionType2 = $reflectionParams[1]->getType();

echo $reflectionType1, PHP_EOL;
var_dump($reflectionType2);
?>

    
```

    int
    NULL

        

</div>

<div class="example">

<div class="title">

ReflectionParameter::getType Usage in PHP 8.0.0 and later

</div>

As of PHP 8.0.0, this method may return a `ReflectionNamedType` instance or a `ReflectionUnionType` instance. The latter is a collection of the former. To analyze a type, it is often convenient to normalize it to an array of `ReflectionNamedType` objects. The following function will return an array of `0` or more `ReflectionNamedType` instances.

```
<?php
function getAllTypes(ReflectionParameter $reflectionParameter): array
{
    $reflectionType = $reflectionParameter->getType();

    if (!$reflectionType) return [];

    return $reflectionType instanceof ReflectionUnionType
        ? $reflectionType->getTypes()
        : [$reflectionType];
}
?>

   
```

</div>

# See Also

ReflectionParameter::hasType, ReflectionType::\_\_toString
