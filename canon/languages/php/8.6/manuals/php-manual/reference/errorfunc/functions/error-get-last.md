<!-- Source: PHP Documentation, php/doc-en, reference/errorfunc/functions/error-get-last.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

error_get_last

Get the last occurred error

# Description

    array error_get_last()

Gets information about the last error that occurred.

# Parameters

# Return Values

Returns an associative array describing the last error with keys "type", "message", "file" and "line". If the error has been caused by a PHP internal function then the "message" begins with its name. Returns `null` if there hasn't been an error yet.

As of PHP 8.5.0, for fatal errors with [fatal_error_backtraces](#ini.fatal-error-backtraces) enabled, the array also contains a `"trace"` key with the backtrace as an `array`. Fatal errors caused by uncaught exceptions do not include this key.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | The returned array now includes a `"trace"` key when a fatal error backtrace is available. |

# Examples

<div class="example">

<div class="title">

An `error_get_last` example

</div>

```
<?php
echo $a;
print_r(error_get_last());
?>

    
```

    Array
    (
        [type] => 8
        [message] => Undefined variable: a
        [file] => C:\WWW\index.php
        [line] => 2
    )

        

</div>

# See Also

[Error constants](#errorfunc.constants), Variable `$php_errormsg`, `error_clear_last`, [Directive `display_errors`](#ini.display-errors), [Directive `html_errors`](#ini.html-errors), [Directive `xmlrpc_errors`](#ini.xmlrpc-errors)
