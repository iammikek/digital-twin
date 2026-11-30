<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionfunctionabstract/getattributes.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionFunctionAbstract::getAttributes

Gets Attributes

# Description

    array ReflectionFunctionAbstract::getAttributes([string $name = null], [int $flags = 0])

Returns all attributes declared on this function or method as an array of `ReflectionAttribute`.

# Parameters

# Return Values

Array of attributes, as a `ReflectionAttribute` object.

# Examples

<div class="example">

<div class="title">

Basic usage with a class method

</div>

```
<?php
#[Attribute]
class Fruit {
}

#[Attribute]
class Red {
}

class Factory {
    #[Fruit]
    #[Red]
    public function makeApple(): string
    {
        return 'apple';
    }
}

$method = new ReflectionMethod('Factory', 'makeApple');
$attributes = $method->getAttributes();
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

Basic usage with a function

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
function makeApple(): string
{
    return 'apple';
}

$function = new ReflectionFunction('makeApple');
$attributes = $function->getAttributes();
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

#[Fruit]
#[Red]
function makeApple(): string
{
    return 'apple';
}

$function = new ReflectionFunction('makeApple');
$attributes = $function->getAttributes('Fruit');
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

#[Fruit]
#[Red]
function makeApple(): string
{
    return 'apple';
}

$function = new ReflectionFunction('makeApple');
$attributes = $function->getAttributes('Color', ReflectionAttribute::IS_INSTANCEOF);
print_r(array_map(fn($attribute) => $attribute->getName(), $attributes));
?>

    
```

    Array
    (
        [0] => Red
    )

        

</div>

# See Also

ReflectionClass::getAttributes, ReflectionClassConstant::getAttributes, ReflectionParameter::getAttributes, ReflectionProperty::getAttributes
