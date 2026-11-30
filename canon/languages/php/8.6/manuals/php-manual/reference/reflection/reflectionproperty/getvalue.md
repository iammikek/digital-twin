<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionproperty/getvalue.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionProperty::getValue

Gets value

# Description

    mixed ReflectionProperty::getValue([object $object = null])

Gets the property's value.

# Parameters

`object`  
If the property is non-static an object must be provided to fetch the property from. If you want to fetch the default property without providing an object use ReflectionClass::getDefaultProperties instead.

# Return Values

The current value of the property.

# Changelog

| Version | Description |
|----|----|
| 8.1.0 | Private and protected properties can be accessed by ReflectionProperty::getValue right away. Previously, they needed to be made accessible by calling ReflectionProperty::setAccessible; otherwise a `ReflectionException` was thrown. |
| 8.0.0 | `object` is nullable now. |

# Examples

<div class="example">

<div class="title">

ReflectionProperty::getValue example

</div>

```
<?php
class Foo {
    public static $staticProperty = 'foobar';
    
    public $property = 'barfoo';
    protected $privateProperty = 'foofoo';
}

$reflectionClass = new ReflectionClass('Foo');

var_dump($reflectionClass->getProperty('staticProperty')->getValue());
var_dump($reflectionClass->getProperty('property')->getValue(new Foo));

$reflectionProperty = $reflectionClass->getProperty('privateProperty');
$reflectionProperty->setAccessible(true); // only required prior to PHP 8.1.0
var_dump($reflectionProperty->getValue(new Foo));
?>

    
```

    string(6) "foobar"
    string(6) "barfoo"
    string(6) "foofoo"

        

</div>

# See Also

ReflectionProperty::setValue, ReflectionProperty::setAccessible, ReflectionClass::getDefaultProperties, ReflectionClass::getStaticPropertyValue
