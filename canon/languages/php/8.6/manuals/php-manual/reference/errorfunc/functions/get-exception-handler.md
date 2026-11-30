<!-- Source: PHP Documentation, php/doc-en, reference/errorfunc/functions/get-exception-handler.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

get_exception_handler

Gets the user-defined exception handler function

# Description

    callable get_exception_handler()

Returns the current exception handler function, if any.

# Parameters

# Return Values

Returns the currently defined exception handler. If no handler is defined, `null` is returned.

The returned handler is the exact callable value that was passed to `set_exception_handler` to define it.

# Examples

<div class="example">

<div class="title">

`get_exception_handler` example

</div>

```
<?php

$handler = function (Throwable $ex) {
     echo "Exception: " . $ex::class . ": " . $ex->getMessage() . "\n";
};

var_dump(get_exception_handler()); // NULL

set_exception_handler($handler);

var_dump(get_exception_handler() === $handler); // bool(true)

?>

   
```

</div>

# Notes

> [!TIP]
> Prior to PHP 8.5.0, this functionality can be provided by the following polyfill:
>
> <div class="informalexample">
>
> ```
> <?php
> if (!function_exists('get_exception_handler')) {
>     function noop_exception_handler() {
>     }
>     function get_exception_handler(): ?callable {
>         $handler = set_exception_handler('noop_exception_handler');
>         restore_exception_handler();
>         return $handler;
>     }
> }
> ?>
>
>     
> ```
>
> </div>

# See Also

set_exception_handler

restore_exception_handler

restore_error_handler

error_reporting

Exceptions
