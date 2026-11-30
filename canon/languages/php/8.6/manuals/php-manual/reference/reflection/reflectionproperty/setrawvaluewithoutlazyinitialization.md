<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionproperty/setrawvaluewithoutlazyinitialization.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionProperty::setRawValueWithoutLazyInitialization

Set raw property value without triggering lazy initialization

# Description

    void ReflectionProperty::setRawValueWithoutLazyInitialization(object $object, mixed $value)

Sets (changes) the property's value without triggering lazy initialization and without calling hook functions. The property is marked as non-lazy and can be accessed afterwards without triggering lazy initialization. The property must not be dynamic, static, or virtual, and the object must be an instance of a user defined class or `stdClass`.

If this was the last lazy property, the object is marked as non-lazy and the initializer or factory function is detached.

# Parameters

`object`  
The object to change the property on.

`value`  
The new value.

# Return Values

# See Also

Lazy objects

ReflectionProperty::skipLazyInitialization

ReflectionClass::newLazyGhost
