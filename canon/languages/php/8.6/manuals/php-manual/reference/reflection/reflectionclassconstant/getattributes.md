<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclassconstant/getattributes.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClassConstant::getAttributes

Gets Attributes

# Description

    array ReflectionClassConstant::getAttributes([string $name = null], [int $flags = 0])

Returns all attributes declared on this class constant as an array of `ReflectionAttribute`.

# Parameters

# Return Values

Array of attributes, as a `ReflectionAttribute` object.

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

class Basket {
    #[Fruit]
    #[Red]
    public const APPLE = 'apple';
}

$classConstant = new ReflectionClassConstant('Basket', 'APPLE');
$attributes = $classConstant->getAttributes();
print_r(array_map(fn($attribute) => $attribute->getName(), $attributes));
?>

    
```

    Array
    (
        [0] => Fruit
        [1] => Red
    )

        

</div>

<div class="example">

<div class="title">

Filtering results by class name

</div>

```
<?php
#[Attribute]
class Fruit {
}

#[Attribute]
class Red {
}

class Basket {
    #[Fruit]
    #[Red]
    public const APPLE = 'apple';
}

$classConstant = new ReflectionClassConstant('Basket', 'APPLE');
$attributes = $classConstant->getAttributes('Fruit');
print_r(array_map(fn($attribute) => $attribute->getName(), $attributes));
?>

    
```

    Array
    (
        [0] => Fruit
    )

        

</div>

<div class="example">

<div class="title">

Filtering results by class name, with inheritance

</div>

```
<?php
interface Color {
}

#[Attribute]
class Fruit {
}

#[Attribute]
class Red implements Color {
}

class Basket {
    #[Fruit]
    #[Red]
    public const APPLE = 'apple';
}

$classConstant = new ReflectionClassConstant('Basket', 'APPLE');
$attributes = $classConstant->getAttributes('Color', ReflectionAttribute::IS_INSTANCEOF);
print_r(array_map(fn($attribute) => $attribute->getName(), $attributes));
?>

    
```

    Array
    (
        [0] => Red
    )

        

</div>

# See Also

ReflectionClass::getAttributes, ReflectionFunctionAbstract::getAttributes, ReflectionParameter::getAttributes, ReflectionProperty::getAttributes
