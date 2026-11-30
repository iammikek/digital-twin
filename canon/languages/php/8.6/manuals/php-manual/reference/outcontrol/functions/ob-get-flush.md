<!-- Source: PHP Documentation, php/doc-en, reference/outcontrol/functions/ob-get-flush.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ob_get_flush

Flush (send) the return value of the active output handler, return the contents of the active output buffer and turn it off

# Description

    string ob_get_flush()

This function calls the output handler (with the `PHP_OUTPUT_HANDLER_FINAL` flag), flushes (sends) it's return value, returns the contents of the active output buffer and turns off the active output buffer.

`ob_get_flush` will fail without an active output buffer started with the `PHP_OUTPUT_HANDLER_REMOVABLE` flag.

`ob_get_flush` will flush (send) the return value of the output handler even if the active output buffer was started without the `PHP_OUTPUT_HANDLER_FLUSHABLE` flag.

# Parameters

# Return Values

Returns the contents of the active output buffer on success or `false` on failure.

# Errors/Exceptions

If the function fails it generates an `E_NOTICE`.

# Examples

<div class="example">

<div class="title">

`ob_get_flush` example

</div>

```
<?php
//using output_buffering=On
print_r(ob_list_handlers());

//save buffer in a file
$buffer = ob_get_flush();
file_put_contents('buffer.txt', $buffer);

print_r(ob_list_handlers());
?>

    
```

    Array
    (
        [0] => default output handler
    )
    Array
    (
    )

        

</div>

# See Also

`ob_start`, `ob_get_contents`, `ob_flush`, `ob_end_flush`, `ob_get_clean`
