<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionproperty/getdefaultvalue.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionProperty::getDefaultValue

Returns the default value declared for a property

# Description

    mixed ReflectionProperty::getDefaultValue()

Gets the implicit or explicitly declared default value for a property.

# Parameters

# Return Values

The default value if the property has any default value (including `null`). If there is no default value, then `null` is returned. It is not possible to differentiate between a `null` default value and an uninitialized typed property. Use ReflectionProperty::hasDefaultValue to detect the difference.

> [!NOTE]
> For [promoted properties](#language.oop5.decon.constructor.promotion), the default value is only applied to the constructor parameter, not to the property itself, so this method returns `null` and ReflectionProperty::hasDefaultValue returns `false`. Use ReflectionParameter::getDefaultValue on the matching constructor parameter to get it.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | Calling ReflectionProperty::getDefaultValue for properties without default values has been deprecated. |

# Examples

<div class="example">

<div class="title">

ReflectionProperty::getDefaultValue example

</div>

```
<?php
class Foo {
    public $bar = 1;
    public ?int $baz;
    public int $boing = 0;
    public function __construct(public string $bak = "default") { }
}

$ro = new ReflectionClass(Foo::class);
var_dump($ro->getProperty('bar')->getDefaultValue());
var_dump($ro->getProperty('baz')->getDefaultValue());
var_dump($ro->getProperty('boing')->getDefaultValue());
var_dump($ro->getProperty('bak')->getDefaultValue());
?>

 
```

    int(1)
    NULL
    int(0)
    NULL

     

</div>

# See Also

ReflectionProperty::hasDefaultValue
