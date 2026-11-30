<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-getuid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_getuid

Return the real user ID of the current process

# Description

    int posix_getuid()

Return the numeric real user ID of the current process.

# Parameters

# Return Values

Returns the user id, as an `int`

# Examples

<div class="example">

<div class="title">

Example use of `posix_getuid`

</div>

```
<?php
echo posix_getuid(); //10000
?>

    
```

</div>

# See Also

`posix_getpwuid`, POSIX man page GETUID(2)
