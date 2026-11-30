<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/newinstance.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::newInstance

Creates a new class instance from given arguments

# Description

    object ReflectionClass::newInstance(mixed $args)

Creates a new instance of the class. The given arguments are passed to the class constructor.

# Parameters

`args`  
Accepts a variable number of arguments which are passed to the class constructor, much like `call_user_func`.

# Return Values

# Errors/Exceptions

A `ReflectionException` if the class constructor is not public.

A `ReflectionException` if the class does not have a constructor and the `args` parameter contains one or more parameters.

# See Also

ReflectionClass::newInstanceArgs, ReflectionClass::newInstanceWithoutConstructor
