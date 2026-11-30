<!-- Source: PHP Documentation, php/doc-en, language/control-structures/finally.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# finally

A [`finally`](#control-structures.finally) block may also be specified after or instead of [`catch`](#control-structures.catch) blocks. Code within the [`finally`](#control-structures.finally) block will always be executed after the [`try`](#control-structures.try) and [`catch`](#control-structures.catch) blocks, even if a [`return`](#function.return) or [`yield`](#control-structures.yield) statement is encountered, or if a Throwable error is not caught or is rethrown. It will be executed prior to resuming the normal execution flow. The only exception to this rule is when the script is terminated abruptly, such as by a call to `exit` or by a fatal error (for example, when the maximum execution time is exceeded).

<div class="example">

<div class="title">

Throwable error handling with a [`finally`](#control-structures.finally) block

</div>

```
<?php
function inverse($x) {
    return 1/$x;
}

try {
    echo inverse(5) . "\n";
} catch (DivisionByZeroError $e) {
    echo 'Caught error: ', $e->getMessage(), "\n";
} finally {
    echo "First finally.\n";
}

try {
    echo inverse(0) . "\n";
} catch (DivisionByZeroError $e) {
    echo 'Caught error: ', $e->getMessage(), "\n";
} finally {
    echo "Second finally.\n";
}

// Continue execution
echo "Hello World\n";

  
```

    0.2
    First finally.
    Caught error: Division by zero
    Second finally.
    Hello World

      

</div>

When the call stack is unwound after a Throwable error has been thrown, all [`finally`](#control-structures.finally) blocks it encounters along the way will be executed. In other words, nested [`finally`](#control-structures.finally) blocks are executed even if the Throwable error is not caught by an adjacent [`catch`](#control-structures.catch) block.

<div class="example">

<div class="title">

All [`finally`](#control-structures.finally) blocks will be executed

</div>

```
   
<?php
try {
    try {
        throw new Exception();
    } finally {
        echo "Inner finally\n";
    }
} catch (Exception $e) {
} finally {
    echo "Outer finally\n";
}

  
```

    Inner finally
    Outer finally

      

</div>

## Interaction between a [`finally`](#control-structures.finally) block and a [`return`](#function.return) statement

One notable interaction is between the [`finally`](#control-structures.finally) block and a [`return`](#function.return) statement. If a [`return`](#function.return) statement is encountered inside either the [`try`](#control-structures.try) or the [`catch`](#control-structures.catch) block, the [`finally`](#control-structures.finally) block will still be executed. Moreover, the [`return`](#function.return) statement is evaluated when encountered, but the result will be returned after the [`finally`](#control-structures.finally) block is executed. Additionally, if the [`finally`](#control-structures.finally) block also contains a [`return`](#function.return) statement, the value from the [`finally`](#control-structures.finally) block is returned.

<div class="example">

<div class="title">

Interaction between [`return`](#function.return) in [`finally`](#control-structures.finally) block and a previous [`return`](#function.return)

</div>

```
<?php
function testReturnTry() {
    try {
        echo 'Within try', "\n";
        return 'try';
    } finally {
        echo 'Within finally', "\n";
        return 'finally';
    }
}

function testReturnCatch() {
    try {
        throw new Exception('foo');
    } catch (Exception $e) {
        echo 'Within catch', "\n";
        return 'catch';
    } finally {
        echo 'Within finally', "\n";
        return 'finally';
    }
}

echo testReturnTry(), "\n";
echo testReturnCatch(), "\n";


   
```

    Within try
    Within finally
    finally
    Within catch
    Within finally
    finally

       

</div>

<div class="example">

<div class="title">

Interaction between the [`finally`](#control-structures.finally) block and [`return`](#function.return)

</div>

```
<?php
function testReturnTry() {
    try {
        return 'try';
    } finally {
        echo 'finally ';
    }
}

function testReturnCatch() {
    try {
        throw new Exception('foo');
    } catch (Exception $e) {
        return 'catch';
    } finally {
        echo 'finally ';
    }
}

echo testReturnTry(), "\n";
echo testReturnCatch(), "\n";

   
```

    finally try
    finally catch

       

</div>

A [`return`](#function.return) statement in a [`finally`](#control-structures.finally) block also discards any exception that is being propagated when the [`finally`](#control-structures.finally) block is executed: an exception thrown in the [`try`](#control-structures.try) block that is not caught, or an exception thrown or rethrown in a [`catch`](#control-structures.catch) block. No error is reported, and the function returns the value from the [`finally`](#control-structures.finally) block as if no exception had been thrown.

<div class="example">

<div class="title">

A [`return`](#function.return) in a [`finally`](#control-structures.finally) block discards a rethrown exception

</div>

```
<?php
function process() {
    try {
        throw new Exception('Original exception');
    } catch (Exception $e) {
        echo 'Caught: ', $e->getMessage(), "\n";
        throw $e;
    } finally {
        echo 'Within finally', "\n";
        return 'finally';
    }
}

try {
    echo process(), "\n";
} catch (Exception $e) {
    echo 'This is never reached', "\n";
}

   
```

    Caught: Original exception
    Within finally
    finally

       

</div>

Unlike [`return`](#function.return), leaving a [`finally`](#control-structures.finally) block with a [`break`](#control-structures.break), [`continue`](#control-structures.continue) or [`goto`](#control-structures.goto) statement is not allowed, and results in a compile-time fatal error. Loops entirely contained within the [`finally`](#control-structures.finally) block may still use `break` and `continue`.

## Interaction between a [`finally`](#control-structures.finally) block and an exception thrown in a [`try`](#control-structures.try) block

If both the [`try`](#control-structures.try) block and the [`finally`](#control-structures.finally) block throw an exception, the exception thrown from the [`finally`](#control-structures.finally) block is the one that is propagated, and the exception thrown from the [`try`](#control-structures.try) block will be used as its previous exception.

<div class="example">

<div class="title">

Exception in try and in finally

</div>

```
<?php

try {
    try {
        throw new Exception(message: 'Third', previous: new Exception('Fourth'));
    } finally {
        throw new Exception(message: 'First', previous: new Exception('Second'));
    }
} catch (Exception $e) {
    var_dump(
        $e->getMessage(),
        $e->getPrevious()->getMessage(),
        $e->getPrevious()->getPrevious()->getMessage(),
        $e->getPrevious()->getPrevious()->getPrevious()->getMessage(),
    );
}

   
```

    string(5) "First"
    string(6) "Second"
    string(5) "Third"
    string(6) "Fourth"

       

</div>

## Behaviour of a [`finally`](#control-structures.finally) block in a [Generator](#language.generators)

If, during the traversal of a generator, a Throwable error is thrown, the [`finally`](#control-structures.finally) block within the generator will be executed, as it is the previous element of the call stack.

<div class="example">

<div class="title">

[`finally`](#control-structures.finally) block being run when an Exception has been thrown

</div>

```
    
<?php
function generate()
{
    try {
        yield 1;
        yield 2;
    } catch (Exception $e) {
        echo 'catch';
    } finally {
        echo "finally\n";
    }
}

try {
    foreach (generate() as $i) {
        echo $i, "\n";
        throw new Exception();
    }
} catch (Exception $e) {
    echo 'outer catch';
}

   
```

    1
    finally
    outer catch

       

</div>

It is possible to [`yield`](#control-structures.yield) within a [`finally`](#control-structures.finally) block, but if a Throwable error occurs and is not caught within the [`foreach`](#control-structures.foreach), a `Cannot yield from finally in a force-closed generator` Error is thrown.

<div class="example">

<div class="title">

Error when [`yield`](#control-structures.yield)ing in a [`finally`](#control-structures.finally) block when an Exception has been thrown

</div>

```
<?php
function generate()
{
    try {
        yield 1;
        yield 2;
    } catch (Exception $e) {
        echo 'catch';
    } finally {
        echo "finally\n";
        yield 3;
    }
}

try {
    foreach (generate() as $i) {
        echo $i, "\n";
        throw new Exception();
    }
} catch (Exception $e) {
    echo 'outer catch';
}

   
```

    1
    finally

    Fatal error: Uncaught Exception in /in/GbFmu:19
    Stack trace:
    #0 {main}

    Next Error: Cannot yield from finally in a force-closed generator in /in/GbFmu:12
    Stack trace:
    #0 /in/GbFmu(19): generate()
    #1 {main}
      thrown in /in/GbFmu on line 12

       

</div>

## Interaction between a [`finally`](#control-structures.finally) block and a call to `exit`

When `exit` is called within a [`try`](#control-structures.try) or a [`catch`](#control-structures.catch) block, all [`finally`](#control-structures.finally) blocks are skipped.

<div class="example">

<div class="title">

Interaction between a [`finally`](#control-structures.finally) block and `exit` called in a [`try`](#control-structures.try) block

</div>

```
<?php
try {
    echo 'quit';
    exit(0);
} finally {
    echo 'finally';
}

   
```

    quit

       

</div>

<div class="example">

<div class="title">

Interaction between a [`finally`](#control-structures.finally) block and `exit` called in a [`catch`](#control-structures.catch) block

</div>

```
<?php
try {
    throw new Exception('foo');
} catch (Exception $e) {
    echo 'catch';
    exit(0);
} finally {
    echo 'finally ';
}

   
```

    catch

       

</div>

<div class="example">

<div class="title">

All [`finally`](#control-structures.finally) blocks are skipped when `exit` is called

</div>

```
<?php
try {
    try {
        echo 'quit';
        exit(0);
    } finally {
        echo 'inner finally ';
    }
} finally {
    echo 'outer finally';
}

   
```

    quit

       

</div>

When `exit` is called within a [`finally`](#control-structures.finally) block, all outer [`finally`](#control-structures.finally) blocks are skipped.

<div class="example">

<div class="title">

Skipping an outer [`finally`](#control-structures.finally) block by calling `exit`

</div>

```
<?php
try {
    try {
        echo 'try', "\n";
    } finally {
        echo 'inner finally ';
        exit(0);
    }
} finally {
    echo 'outer finally';
}

   
```

    try
    inner finally

       

</div>

### Edge case of calling `exit` in a [`foreach`](#control-structures.foreach) over a generator

This one edge case behaviour is highly dependent on which version of PHP the code is executed with.

<div class="informalexample">

```
<?php
function generate()
{
    try {
        yield 1;
        yield 2;
    } catch (Exception $e) {
        echo 'catch';
    } finally {
        echo "inner finally\n";
    }
}

try {
    foreach (generate() as $i) {
        echo $i, "\n";
        exit(0);
    }
} finally {
    echo "outer finally\n";
}

    
```

Output of the above example prior to PHP 7.1.14, in PHP 7.2.0 and 7.2.1, and as of PHP 8.0.0

    1
    inner finally

        

Output of the above example as of PHP 7.1.14 and 7.2.2, and prior to PHP 8.0.0

    1

        

</div>
