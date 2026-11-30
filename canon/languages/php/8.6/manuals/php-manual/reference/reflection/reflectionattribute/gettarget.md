<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionattribute/gettarget.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionAttribute::getTarget

Returns the target on which the attribute is declared

# Description

    int ReflectionAttribute::getTarget()

Returns the kind of declaration to which this attribute is applied. This is distinct from the set of targets permitted by the attribute class.

# Parameters

# Return Values

Returns the corresponding [`Attribute::TARGET_*` constant](#attribute.constants). The permitted targets of the attribute class can instead be obtained from the flags property of its `Attribute` instance.

# Examples

<div class="example">

<div class="title">

Distinguishing actual and permitted attribute targets

</div>

```
<?php
#[Attribute(Attribute::TARGET_CLASS | Attribute::TARGET_PROPERTY)]
class Marker {}

#[Marker]
class Example
{
    #[Marker]
    public $value;
}

$class = new ReflectionClass(Example::class);
$property = new ReflectionProperty(Example::class, 'value');

var_dump($class->getAttributes(Marker::class)[0]->getTarget());
var_dump($property->getAttributes(Marker::class)[0]->getTarget());

$definition = new ReflectionClass(Marker::class);
var_dump($definition->getAttributes(Attribute::class)[0]->newInstance()->flags);
?>

   
```

    int(1)
    int(8)
    int(9)

       

</div>
