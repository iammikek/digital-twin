<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionproperty/skiplazyinitialization.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionProperty::skipLazyInitialization

Marks property as non-lazy

# Description

    void ReflectionProperty::skipLazyInitialization(object $object)

Marks a property as non-lazy such that it can be accessed directly without triggering lazy initialization. The property is initialized to its default value, if any. The property must not be dynamic, static, or virtual, and the object must be an instance of a user defined class or `stdClass`.

If this was the last lazy property, the object is marked as non-lazy and the initializer or factory function is detached.

# Parameters

`object`  
The object to mark the property on.

# Return Values

# See Also

Lazy objects

ReflectionProperty::setRawValueWithoutLazyInitialization

ReflectionClass::newLazyGhost
