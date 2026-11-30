<!-- Source: PHP Documentation, php/doc-en, reference/outcontrol/functions/ob-get-clean.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ob_get_clean

Get the contents of the active output buffer and turn it off

# Description

    string ob_get_clean()

This function calls the output handler (with the `PHP_OUTPUT_HANDLER_CLEAN` and `PHP_OUTPUT_HANDLER_FINAL` flags), discards it's return value, returns the contents of the active output buffer and turns off the active output buffer.

`ob_get_clean` will fail without an active output buffer started with the `PHP_OUTPUT_HANDLER_REMOVABLE` flag.

`ob_get_clean` will discard the contents of the active output buffer even if it was started without the `PHP_OUTPUT_HANDLER_CLEANABLE` flag.

# Parameters

# Return Values

Returns the contents of the active output buffer on success or `false` on failure.

> [!CAUTION]
> `ob_get_clean` will return false but will not generate an `E_NOTICE` if there is no active output buffer.

# Errors/Exceptions

If the function fails it generates an `E_NOTICE`.

# Examples

<div class="example">

<div class="title">

A simple `ob_get_clean` example

</div>

```
<?php

ob_start();

echo "Hello World";

$out = ob_get_clean();
$out = strtolower($out);

var_dump($out);
?>

    
```

    string(11) "hello world"


        

</div>

# See Also

`ob_start`, `ob_get_contents`, `ob_clean`, `ob_end_clean`, `ob_get_flush`
