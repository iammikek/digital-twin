<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionmethod/getclosure.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionMethod::getClosure

Returns a dynamically created closure for the method

# Description

    Closure ReflectionMethod::getClosure([object $object = null])

Create a closure which will call the method.

# Parameters

`object`  
Forbidden for static methods, required for other methods.

# Return Values

Returns the newly created `Closure`.

# Errors/Exceptions

Throws a `ValueError` if `object` is `null` but the method is non-static.

Throws a `ReflectionException` if `object` is not an instance of the class this method was declared in.

# Changelog

| Version | Description               |
|---------|---------------------------|
| 8.0.0   | `object` is now nullable. |

# See Also

First class callable syntax
