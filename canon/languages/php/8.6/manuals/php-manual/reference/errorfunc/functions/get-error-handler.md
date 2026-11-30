<!-- Source: PHP Documentation, php/doc-en, reference/errorfunc/functions/get-error-handler.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

get_error_handler

Gets the user-defined error handler function

# Description

    callable get_error_handler()

Returns the current error handler function, if any.

# Parameters

# Return Values

Returns the currently defined error handler (if any). If the built-in error handler is used `null` is returned.

The returned handler is the exact callable value that was passed to `set_error_handler` to define it.

# Examples

<div class="example">

<div class="title">

`get_error_handler` example

</div>

```
<?php

$handler = function (int $errno, string $errstr, ?string $errfile, ?int $errline) {
     echo "Error: " . $errstr . "\n";
};

var_dump(get_error_handler()); // NULL

set_error_handler($handler);

var_dump(get_error_handler() === $handler); // bool(true)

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
> if (!function_exists('get_error_handler')) {
>     function noop_error_handler() {
>     }
>     function get_error_handler(): ?callable {
>         $handler = set_error_handler('noop_error_handler');
>         restore_error_handler();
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

error_reporting

set_error_handler

restore_error_handler

trigger_error

error level constants
