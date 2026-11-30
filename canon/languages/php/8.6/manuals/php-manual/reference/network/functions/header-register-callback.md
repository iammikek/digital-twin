<!-- Source: PHP Documentation, php/doc-en, reference/network/functions/header-register-callback.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

header_register_callback

Call a header function

# Description

    true header_register_callback(callable $callback)

Registers a function that will be called when PHP starts sending output.

The `callback` is executed just after PHP prepares all headers to be sent, and before any other output is sent, creating a window to manipulate the outgoing headers before being sent.

> [!WARNING]
> Callbacks are not stacked. Subsequent calls to `header_register_callback` will silently de-register any existing `callback`, regardless of where it was set. Be aware that dependencies may overwrite the callback. Troubleshooting this scenario can be difficult.

# Parameters

`callback`  
Function called just before the headers are sent. It gets no parameters and the return value is ignored.

# Return Values

# Changelog

| Version | Description                                        |
|---------|----------------------------------------------------|
| 8.6.0   | Now has a return type of `true` instead of `bool`. |

# Examples

<div id="header-register-callback.example.basic" class="example">

<div class="title">

`header_register_callback` example

</div>

```
<?php

header('Content-Type: text/plain');
header('X-Test: foo');

function foo() {
 foreach (headers_list() as $header) {
   if (strpos($header, 'X-Powered-By:') !== false) {
     header_remove('X-Powered-By');
   }
   header_remove('X-Test');
 }
}

$result = header_register_callback('foo');
echo "a";
?>

   
```

    Content-Type: text/plain

    a

       

</div>

# Notes

`header_register_callback` is executed just as the headers are about to be sent out, so any output from this function can break output.

# See Also

headers_list

header_remove

header
