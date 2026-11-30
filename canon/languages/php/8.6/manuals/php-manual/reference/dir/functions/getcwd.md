<!-- Source: PHP Documentation, php/doc-en, reference/dir/functions/getcwd.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

getcwd

Gets the current working directory

# Description

    string getcwd()

Gets the current working directory.

# Parameters

# Return Values

Returns the current working directory on success, or `false` on failure.

On some Unix variants, `getcwd` will return `false` if any one of the parent directories does not have the readable or search mode set, even if the current directory does. See `chmod` for more information on modes and permissions.

# Examples

<div class="example">

<div class="title">

`getcwd` example

</div>

```
<?php

// current directory
echo getcwd() . "\n";

chdir('cvs');

// current directory
echo getcwd() . "\n";

?>

     
```

    /home/didou
    /home/didou/cvs

         

</div>

# Notes

> [!CAUTION]
> If the PHP interpreter has been built with ZTS (Zend Thread Safety) enabled, the current working directory returned by `getcwd` may be different from that returned by operating system interfaces. External libraries (invoked through [FFI](#book.ffi)) which depend on the current working directory will be affected.

# See Also

`chdir`, `chmod`
