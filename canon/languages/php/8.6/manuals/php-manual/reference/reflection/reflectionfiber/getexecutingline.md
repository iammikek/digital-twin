<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionfiber/getexecutingline.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionFiber::getExecutingLine

Get the line number of the current execution point

# Description

    int ReflectionFiber::getExecutingLine()

Returns the line number of the current execution point in the reflected `Fiber`. If the reflected fiber is used outside a user-defined function, `null` is returned. If the fiber has not been started or has terminated, an `Error` is thrown.

# Parameters

# Return Values

The line number of the current execution point in the fiber.
