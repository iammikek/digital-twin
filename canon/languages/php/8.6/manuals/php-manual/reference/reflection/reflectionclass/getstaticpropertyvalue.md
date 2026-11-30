<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/getstaticpropertyvalue.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::getStaticPropertyValue

Gets static property value

# Description

    mixed ReflectionClass::getStaticPropertyValue(string $name, [mixed $default])

Gets the value of a static property on this class.

# Parameters

`name`  
The name of the static property for which to return a value.

`default`  
A default value to return in case the class does not declare a static property with the given `name`. If the property does not exist and this argument is omitted, a `ReflectionException` is thrown.

# Return Values

The value of the static property.

# Examples

<div class="example">

<div class="title">

Basic usage of ReflectionClass::getStaticPropertyValue

</div>

```
<?php
class Apple {
    public static $color = 'Red';
}

$class = new ReflectionClass('Apple');
var_dump($class->getStaticPropertyValue('color'));
?>

    
```

    string(3) "Red"

        

</div>

# See Also

ReflectionClass::getStaticProperties, ReflectionClass::setStaticPropertyValue
