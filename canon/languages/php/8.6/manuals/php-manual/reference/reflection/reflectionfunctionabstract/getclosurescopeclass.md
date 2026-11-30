<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionfunctionabstract/getclosurescopeclass.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionFunctionAbstract::getClosureScopeClass

Returns the class corresponding to the scope inside a closure

# Description

    ReflectionClass ReflectionFunctionAbstract::getClosureScopeClass()

Returns the class as a `ReflectionClass` that corresponds to the scope inside the `Closure`.

# Parameters

# Return Values

Returns a `ReflectionClass` corresponding to the class whose scope is being used inside the `Closure`. If the function is not a closure or if it has global scope `null` is returned instead.

# See Also

ReflectionFunctionAbstract::getClosureCalledClass

ReflectionFunctionAbstract::getClosureThis
