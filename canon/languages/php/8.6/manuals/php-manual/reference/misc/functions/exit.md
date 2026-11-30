<!-- Source: PHP Documentation, php/doc-en, reference/misc/functions/exit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

exit

Terminate the current script with a status code or message

# Description

    never exit([string $status = 0])

Terminates execution of the script. [Shutdown functions](#function.register-shutdown-function) and [object destructors](#language.oop5.decon.destructor) will always be executed even if `exit` is called. However, [`finally`](#control-structures.finally) blocks are never executed.

An exit code of `0` is used to indicate that the program succeeded in its tasks. Any other value indicates some sort of error occurred during execution.

`exit` is a special function, because it has a dedicated token in the parser, as such it can be used like a statement (i.e. without parentheses) to terminate the script with the default status code.

> [!CAUTION]
> It is not possible to disable, or create a namespaced function shadowing the global `exit` function.

# Parameters

`status`  
If `status` is a string, this function prints the `status` just before exiting. The exit code returned by PHP is `0`.

If `status` is an `int`, the exit code returned by PHP will be `status`.

> [!NOTE]
> Exit codes should be in the range `0` to `254`, the exit code `255` is reserved by PHP and should not be used.

> [!WARNING]
> Prior to PHP 8.4.0, `exit` did not follow PHP's standard [type juggling semantics](#language.types.type-juggling.function), nor respect the [`strict_types`](#language.types.declarations.strict) declare.
>
> Any value not of type `int` was cast to `string` including `resource` and `array` values. As of PHP 8.4.0, it follows the usual type juggling semantics and throws a TypeError on invalid values.

# Return Values

As this terminates the PHP script, no value is returned.

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | `exit` is now a proper function, therefore it follows the usual [type juggling semantics](#language.types.type-juggling.function) is affected by the [`strict_types`](#language.types.declarations.strict) declare, can be called with named arguments, and be a [variable functions](#functions.variable-functions). |
| 8.4.0 | A parameterless `exit` called within [shutdown functions](#function.register-shutdown-function) or [object destructors](#language.oop5.decon.destructor) now resets the exit code to `0`; previously the exit code set by an earlier `exit` call was kept. |

# Examples

<div class="example">

<div class="title">

Basic `exit` example

</div>

```
<?php

// exit program normally
exit();
exit(0);

// exit with an error code
exit(1);

?>

   
```

</div>

<div class="example">

<div class="title">

`exit` example with a `string`

</div>

```
<?php

$filename = '/path/to/data-file';
$file = fopen($filename, 'r')
    or exit("unable to open file ($filename)");

?>

   
```

</div>

<div class="example">

<div class="title">

Shutdown functions and destructors run regardless

</div>

```
<?php
class Foo
{
    public function __destruct()
    {
        echo 'Destruct: ' . __METHOD__ . '()' . PHP_EOL;
    }
}

function shutdown()
{
    echo 'Shutdown: ' . __FUNCTION__ . '()' . PHP_EOL;
}

$foo = new Foo();
register_shutdown_function('shutdown');

exit();
echo 'This will not be output.';
?>

   
```

    Shutdown: shutdown()
    Destruct: Foo::__destruct()

       

</div>

<div class="example">

<div class="title">

`exit` as a statement

</div>

```
<?php

// exit program normally with exit code 0
exit;

?>

   
```

</div>

# Notes

> [!WARNING]
> Prior to PHP 8.4.0, `exit` was a language construct and not a function, therefore it was not possible to call it using [variable functions](#functions.variable-functions), or [named arguments](#functions.named-arguments).

# See Also

register_shutdown_function

Shutdown functions

object destructors
