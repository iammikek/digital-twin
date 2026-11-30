<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionfiber/getcallable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionFiber::getCallable

Gets the callable used to create the Fiber

# Description

    callable ReflectionFiber::getCallable()

Returns the callable used to construct the `Fiber`. If the fiber has terminated, an `Error` is thrown.

# Parameters

# Return Values

The callable used to create the `Fiber`.
