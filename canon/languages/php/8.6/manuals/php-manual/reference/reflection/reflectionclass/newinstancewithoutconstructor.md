<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/newinstancewithoutconstructor.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::newInstanceWithoutConstructor

Creates a new class instance without invoking the constructor

# Description

    object ReflectionClass::newInstanceWithoutConstructor()

Creates a new instance of the class without invoking the constructor.

# Parameters

# Return Values

# Errors/Exceptions

A `ReflectionException` if the class is an internal class that cannot be instantiated without invoking the constructor. This exception is limited only to internal classes that are [final](#language.oop5.final).

# See Also

ReflectionClass::newInstance, ReflectionClass::newInstanceArgs
