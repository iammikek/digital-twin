<!-- Source: PHP Documentation, php/doc-en, reference/uopz/functions/uopz-get-exit-status.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uopz_get_exit_status

Retrieve the last set exit status

# Description

    mixed uopz_get_exit_status()

Retrieves the last set exit status, i.e. the value passed to `exit`.

# Parameters

# Return Values

This function returns the last exit status, or `null` if `exit` has not been called.

# Examples

<div id="uopz-get-exit-status.example.basic" class="example">

<div class="title">

`uopz_get_exit_status` example

</div>

```
<?php
exit(123); 
echo uopz_get_exit_status();?>

   
```

    123

       

</div>

# Notes

> [!CAUTION]
> [OPcache](#book.opcache) optimizes away dead code after unconditional exit.

# See Also

uopz_allow_exit
