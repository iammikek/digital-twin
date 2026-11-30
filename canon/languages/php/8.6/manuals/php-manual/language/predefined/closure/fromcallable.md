<!-- Source: PHP Documentation, php/doc-en, language/predefined/closure/fromcallable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Closure::fromCallable

Converts a callable into a closure

# Description

    Closure Closure::fromCallable(callable $callback)

Create and return a new [anonymous function](#functions.anonymous) from given `callback` using the current scope. This method checks if the `callback` is callable in the current scope and throws a TypeError if it is not.

> [!NOTE]
> As of PHP 8.1.0, [First class callable syntax](#functions.first_class_callable_syntax) has the same semantics as this method.

# Parameters

`callback`  
The callable to convert.

# Return Values

Returns the newly created `Closure` or throws a TypeError if the `callback` is not callable in the current scope.

# See Also

Anonymous functions

First class callable syntax
