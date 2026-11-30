<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/setstaticpropertyvalue.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::setStaticPropertyValue

Sets static property value

# Description

    void ReflectionClass::setStaticPropertyValue(string $name, mixed $value)

Sets the value of a static property on this class, regardless of the property's visibility.

ReflectionProperty::setValue can also be used to set the value of static properties.

# Parameters

`name`  
Property name.

`value`  
New property value.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 7.4.9, 8.0.0 | ReflectionClass::setStaticPropertyValue can now set private and protected static properties. Previously, a ReflectionException was thrown. |

# See Also

ReflectionClass::getStaticPropertyValue, ReflectionProperty::setValue
