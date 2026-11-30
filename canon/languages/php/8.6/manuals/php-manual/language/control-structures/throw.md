<!-- Source: PHP Documentation, php/doc-en, language/control-structures/throw.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# throw

The [`throw`](#control-structures.throw) keyword is an expression and may be used in any expression context. It takes a Throwable object as an argument.

> [!CAUTION]
> Prior to PHP 8.0.0, the [`throw`](#control-structures.throw) keyword was a statement and not an expression.

Attempting to [`throw`](#control-structures.throw) a non-Throwable object will throw an Error. As user classes cannot implement Throwable directly, the thrown object must be an instance of Error or Exception, or of a subclass of one of them.

<div class="example">

<div class="title">

Throwing a non-Throwable object

</div>

```
<?php
throw new class {};

   
```

    PHP Fatal error:  Uncaught Error: Cannot throw objects that do not implement Throwable in Command line code:1
    Stack trace:
    #0 {main}

       

</div>

After using [`throw`](#control-structures.throw), the normal flow of execution is halted and the call stack is unwound until the object is caught by a [`catch`](#control-structures.catch) block or the global scope is reached. All [`finally`](#control-structures.finally) blocks encountered along the way are executed. If the global scope is reached, the object is passed to the exception handler set with `set_exception_handler`, if one is set, and the script terminates once the handler returns. Otherwise, the program is terminated with a fatal error containing the stack trace indicating where the Throwable object was thrown.

<div class="example">

<div class="title">

Throwing an Exception in the global scope

</div>

```
<?php
echo "Before exception\n";
throw new Exception('Stop execution');
echo "After exception\n";

  
```

    Before exception
    PHP Fatal error:  Uncaught Exception: Stop execution in Command line code:2
    Stack trace:
    #0 {main}
      thrown in Command line code on line 2

      

</div>

<div class="example">

<div class="title">

Throwing an Exception in a function

</div>

```
   
<?php

function foo() {
    echo "Before exception\n";
    throw new Exception('Stop execution');
    echo "After exception\n";
}

foo();

  
```

    Before exception
    PHP Fatal error:  Uncaught Exception: Stop execution in Command line code:3
    Stack trace:
    #0 Command line code(7): foo()
    #1 {main}
      thrown in Command line code on line 3

      

</div>

As [`throw`](#control-structures.throw) is an expression, it can be used to branch out on the result of another expression if its value is inappropriate.

<div class="example">

<div class="title">

Using throw as an expression

</div>

Only permitted as of PHP 8.0.0.

```
<?php

function test() {
    do_something_risky() or throw new Exception('It did not work');
}

function do_something_risky() {
    return false; // Simulate failure
}

try {
    test();
} catch (Exception $e) {
    print $e->getMessage();
}

  
```

    It did not work

      

</div>

It is possible to handle a thrown Throwable by using a [try-catch](#control-structures.try-catch) block. See the [error handling](#language.error-handling.throwable) section for more information.
