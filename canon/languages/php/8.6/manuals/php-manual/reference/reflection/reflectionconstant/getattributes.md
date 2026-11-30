<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionconstant/getattributes.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionConstant::getAttributes

Gets Attributes

# Description

    array ReflectionConstant::getAttributes([string $name = null], [int $flags = 0])

Returns all attributes declared on this global constant as an array of `ReflectionAttribute`.

# Parameters

# Return Values

Array of attributes, as `ReflectionAttribute` objects.

# Changelog

| Version | Description                 |
|---------|-----------------------------|
| 8.5.0   | This method was introduced. |

# Examples

<div class="example">

<div class="title">

Basic usage

</div>

```
<?php
#[Attribute]
class Fruit {
}

#[Attribute]
class Red {
}

#[Fruit]
#[Red]
const APPLE = 'apple';

$constant = new ReflectionConstant('APPLE');
$attributes = $constant->getAttributes();
print_r(array_map(fn($attribute) => $attribute->getName(), $attributes));
?>

    
```

    Array
    (
        [0] => Fruit
        [1] => Red
    )

        

</div>

# See Also

ReflectionClass::getAttributes

ReflectionClassConstant::getAttributes

ReflectionFunctionAbstract::getAttributes

ReflectionProperty::getAttributes
