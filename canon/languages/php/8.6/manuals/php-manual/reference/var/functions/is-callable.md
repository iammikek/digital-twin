<!-- Source: PHP Documentation, php/doc-en, reference/var/functions/is-callable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

is_callable

Verify that a value can be called as a function from the current scope

# Description

    bool is_callable(mixed $value, [bool $syntax_only = false], [string $callable_name = null])

Verifies that `value` is a `callable`, or that it can be called using the `call_user_func` function.

# Parameters

`value`  
The value to be checked.

`syntax_only`  
If set to `true` the function only verifies that `value` might be a function or method. It will reject any values that are not [invokable](#object.invoke) objects, `Closure`, `string`s, or `array`s that do not have a valid structure to be used as a callback. A valid callable array has 2 entries, the first of which is an object or a string, and the second a string.

`callable_name`  
Receives the "callable name", e.g. `"SomeClass::someMethod"`. Note, however, that despite the implication that `SomeClass::someMethod()` is a callable static method, this is not the case.

# Return Values

Returns `true` if `value` is callable, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Checking whether a string can be called as a function

</div>

```
<?php

function someFunction() {}

$functionVariable = 'someFunction';

var_dump(is_callable($functionVariable, false, $callable_name));

var_dump($callable_name);

?>

    
```

    bool(true)
    string(12) "someFunction"

        

</div>

<div class="example">

<div class="title">

Checking whether an array can be called as a function

</div>

```
<?php

class SomeClass
{
    public function someMethod() {}
}

$anObject = new SomeClass();

$methodVariable = [$anObject, 'someMethod'];

var_dump(is_callable($methodVariable, true, $callable_name));

var_dump($callable_name);

?>

    
```

    bool(true)
    string(21) "SomeClass::someMethod"

        

</div>

<div class="example">

<div class="title">

`is_callable` and constructors

</div>

Despite the fact that constructors are the methods that are called when an object is created, they are not static methods and `is_callable` will return `false` for them. It's not possible to use `is_callable` to check if a class can be instantiated from the current scope.

```
<?php

class Foo
{
    public function __construct() {}

    public function foo() {}
}

var_dump(
    is_callable(['Foo', '__construct']),
    is_callable(['Foo', 'foo'])
);

$foo = new Foo();
var_dump(is_callable([$foo, '__construct']));

?>

    
```

    bool(false)
    bool(false)
    bool(true)

        

</div>

# Notes

An object is always callable if it implements

\_\_invoke()

, and that method is visible in the current scope.

A class name is callable if it implements

\_\_callStatic()

.

If an object implements

\_\_call()

, then this function will return

true

for any method on that object, even if the method is not defined.

This function may trigger autoloading if called with the name of a class.

# See Also

`call_user_func`, `function_exists`, `method_exists`
