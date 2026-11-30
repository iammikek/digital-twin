<!-- Source: PHP Documentation, php/doc-en, reference/uopz/functions/uopz-allow-exit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uopz_allow_exit

Allows control over disabled exit opcode

# Description

    void uopz_allow_exit(bool $allow)

By default uopz disables the exit opcode, so `exit` calls are practically ignored. `uopz_allow_exit` allows to control this behavior.

# Parameters

`allow`  
Whether to allow the execution of exit opcodes or not.

# Return Values

# Examples

<div id="uopz-allow-exit.example.basic" class="example">

<div class="title">

`uopz_allow_exit` example

</div>

```
<?php
exit(1);
echo 1;
uopz_allow_exit(true);
exit(2);
echo 2;
?>

   
```

    1

       

</div>

# Notes

> [!CAUTION]
> [OPcache](#book.opcache) optimizes away dead code after unconditional exit.

# See Also

uopz_get_exit_status
