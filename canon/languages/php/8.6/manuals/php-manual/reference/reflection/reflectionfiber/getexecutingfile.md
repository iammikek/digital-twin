<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionfiber/getexecutingfile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionFiber::getExecutingFile

Get the file name of the current execution point

# Description

    string ReflectionFiber::getExecutingFile()

Returns the full path and file name of the current execution point in the reflected `Fiber`. If the fiber has not been started or has terminated, an `Error` is thrown.

# Parameters

# Return Values

The full path and file name of the reflected fiber. If the reflected fiber is used outside a user-defined function, `null` is returned.
