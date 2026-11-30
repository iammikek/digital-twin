<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/implementsinterface.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::implementsInterface

Implements interface

# Description

    bool ReflectionClass::implementsInterface(ReflectionClass $interface)

Checks whether it implements an interface.

# Parameters

`interface`  
The interface name.

# Return Values

# Errors/Exceptions

ReflectionClass::implementsInterface throws an `ReflectionException` if `interface` is not an interface.

# See Also

ReflectionClass::isInterface, ReflectionClass::isSubclassOf, `interface_exists`, [Object Interfaces](#language.oop5.interfaces)
