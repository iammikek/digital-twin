<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionproperty/getattributes.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionProperty::getAttributes

Gets Attributes

# Description

    array ReflectionProperty::getAttributes([string $name = null], [int $flags = 0])

Returns all attributes declared on this class property as an array of `ReflectionAttribute`.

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
    public string $apple = 'apple';
}

$property = new ReflectionProperty('Basket', 'apple');
$attributes = $property->getAttributes();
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
    public string $apple = 'apple';
}

$property = new ReflectionProperty('Basket', 'apple');
$attributes = $property->getAttributes('Fruit');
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
    public string $apple = 'apple';
}

$property = new ReflectionProperty('Basket', 'apple');
$attributes = $property->getAttributes('Color', ReflectionAttribute::IS_INSTANCEOF);
print_r(array_map(fn($attribute) => $attribute->getName(), $attributes));
?>

    
```

         
    Array
    (
        [0] => Red
    )

        

</div>

# See Also

ReflectionClass::getAttributes, ReflectionClassConstant::getAttributes, ReflectionFunctionAbstract::getAttributes, ReflectionParameter::getAttributes
