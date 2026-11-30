<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionfunctionabstract/getclosurethis.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionFunctionAbstract::getClosureThis

Returns the object which corresponds to \$this inside a closure

# Description

    object ReflectionFunctionAbstract::getClosureThis()

If the function is a non-static closure, get the object bound to `$this` inside the closure.

# Parameters

# Return Values

Return the object instance represented by `$this` inside the `Closure`. If the function is not a closure or if it has no `$this` `null` is returned instead.

# See Also

ReflectionFunctionAbstract::getClosureCalledClass

ReflectionFunctionAbstract::getClosureScopeClass
