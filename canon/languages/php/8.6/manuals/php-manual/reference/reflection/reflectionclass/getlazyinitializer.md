<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/getlazyinitializer.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::getLazyInitializer

Gets lazy initializer

# Description

    callable ReflectionClass::getLazyInitializer(object $object)

Gets the lazy initializer or factory attached to `object`.

# Parameters

`object`  
The object from which to get the initializer.

# Return Values

Returns the initializer if the object is an uninitialized lazy object, `null` otherwise.

# See Also

Lazy objects

ReflectionClass::newLazyGhost
