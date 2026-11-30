<!-- Source: PHP Documentation, php/doc-en, language/control-structures/try-catch.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# try...catch

## try

A [`try`](#control-structures.try) block delimits a segment of code which might [`throw`](#control-structures.throw) a Throwable error that needs handling. A [`try`](#control-structures.try) block *must* have at least one corresponding [`catch`](#control-structures.catch) or [`finally`](#control-structures.finally) block.

When a Throwable error is thrown in a [`try`](#control-structures.try) block, PHP will attempt to find the first matching [`catch`](#control-structures.catch) block to handle the error. If none can be found, the call stack is unwound until a matching [`catch`](#control-structures.catch) block is found or the global scope is reached. An uncaught object is then passed to the exception handler set with `set_exception_handler`, if one is set; otherwise, the script terminates with a fatal error.

## catch

A [`catch`](#control-structures.catch) block defines how to respond to a thrown Throwable error. It specifies one or more subclasses of Throwable (most commonly Exception) it can handle, and optionally a variable to which the exception is assigned.

The first [`catch`](#control-structures.catch) block that matches the class of the thrown Throwable object will handle the error. Normal execution resumes after the [`catch`](#control-structures.catch) block without entering any other matching [`catch`](#control-structures.catch) blocks.

> [!NOTE]
> It is *not* recommended to catch Error objects, as they signal a programming error.

<div class="example">

<div class="title">

Catching an Exception

</div>

```
<?php
try {
    throw new Exception('Error');
} catch (Exception $e) {
    echo 'Caught exception: ', $e->getMessage(), "\n";
}

// Continue execution
echo "Hello World\n";

   
```

    Caught exception: Error
    Hello World

       

</div>

As of PHP 7.1.0, a [`catch`](#control-structures.catch) block may specify a union of Throwable subclasses that the block should handle using the pipe (`|`) character. This is useful when different exceptions from different class hierarchies are handled in the same way.

<div class="example">

<div class="title">

Catching a union of classes to handle

</div>

```
<?php

class MyException extends Exception { }

class MyOtherException extends Exception { }

class Test {
    public function testing() {
        try {
            throw new MyException();
        } catch (MyException | MyOtherException $e) {
            var_dump(get_class($e));
        }
    }
}

$foo = new Test;
$foo->testing();

   
```

    string(11) "MyException"

       

</div>

Multiple [`catch`](#control-structures.catch) blocks can be used to handle different classes of Throwable errors in different ways.

<div class="example">

<div class="title">

Multiple catch blocks

</div>

```
<?php
try {
    do_something_io_related();
} catch (FileNotFoundException $e) {
    // Only catch FileNotFoundException and do something in this case
} catch (MissingPermissionException $e) {
    // Only catch MissingPermissionException and do something different in this case
}

   
```

</div>

Throwables can be [`throw`](#control-structures.throw)n (or re-thrown) within a [`catch`](#control-structures.catch) block.

<div class="example">

<div class="title">

Nested Exception

</div>

```
<?php

class MyException extends Exception { }

class Test {
    public function testing() {
        try {
            try {
                throw new MyException('foo!');
            } catch (MyException $e) {
                // rethrow it
                throw $e;
            }
        } catch (Exception $e) {
            var_dump($e->getMessage());
        }
    }
}

$foo = new Test;
$foo->testing();

   
```

    string(4) "foo!"

       

</div>

> [!CAUTION]
> An object thrown inside a [`catch`](#control-structures.catch) block will *not* be caught by an adjacent [`catch`](#control-structures.catch) block.
>
> <div class="example">
>
> <div class="title">
>
> Sequential catch blocks
>
> </div>
>
> ```
> <?php
>
> class A extends Exception {}
> class B extends Exception {}
>
> try {
>     throw new A;
> } catch (A $e) {
>     throw new B;
> } catch (B) {
>     echo 'Hello';
> }
>
>
>     
> ```
>
>     Fatal error: Uncaught B in /in/K8Tl9:9
>     Stack trace:
>     #0 {main}
>       thrown in /in/K8Tl9 on line 9
>
>         
>
> </div>

As of PHP 8.0.0, the variable name for a caught Throwable is optional. If not specified, the [`catch`](#control-structures.catch) block will still execute but will not have access to the thrown object.

<div class="example">

<div class="title">

Omitting the caught variable

</div>

Only permitted as of PHP 8.0.0.

```
<?php

class SpecificException extends Exception {}

function test() {
    throw new SpecificException('Oopsie');
}

try {
    test();
} catch (SpecificException) {
    print "A SpecificException was thrown, but we don't care about the details.";
}

   
```

    A SpecificException was thrown, but we don't care about the details.

       

</div>

See the [error handling](#language.error-handling.throwable) section for the Throwable hierarchy and how to define custom exceptions.
