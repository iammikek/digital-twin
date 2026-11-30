<!-- Source: PHP Documentation, php/doc-en, reference/outcontrol/functions/ob-end-flush.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ob_end_flush

Flush (send) the return value of the active output handler and turn the active output buffer off

# Description

    bool ob_end_flush()

This function calls the output handler (with the `PHP_OUTPUT_HANDLER_FINAL` flag), flushes (sends) it's return value, discards the contents of the active output buffer and turns off the active output buffer.

`ob_end_flush` will fail without an active output buffer started with the `PHP_OUTPUT_HANDLER_REMOVABLE` flag.

`ob_end_flush` will flush (send) the return value of the output handler even if the active output buffer was started without the `PHP_OUTPUT_HANDLER_FLUSHABLE` flag.

# Parameters

# Return Values

# Errors/Exceptions

If the function fails it generates an `E_NOTICE`.

# Examples

<div class="example">

<div class="title">

`ob_end_flush` example

</div>

The following example shows an easy way to flush and end all output buffers:

```
<?php
  while (@ob_end_flush());
?>

    
```

</div>

# See Also

`ob_start`, `ob_get_contents`, `ob_flush`, `ob_get_flush`, `ob_end_clean`
