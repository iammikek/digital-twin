<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionproperty/getmangledname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionProperty::getMangledName

Gets the mangled name of the property

# Description

    string ReflectionProperty::getMangledName()

Returns the mangled (internal) name of the property, which encodes the visibility scope for private and protected properties.

For public properties, the mangled name is identical to the property name. For protected properties, the mangled name has the form `\0*\0name`. For private properties, the mangled name has the form `\0ClassName\0name`.

# Parameters

# Return Values

The mangled name of the reflected property.

# Changelog

| Version | Description                 |
|---------|-----------------------------|
| 8.5.0   | This method was introduced. |

# See Also

ReflectionProperty::getName
