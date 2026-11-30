<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-getpid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_getpid

Return the current process identifier

# Description

    int posix_getpid()

Return the process identifier of the current process.

# Parameters

# Return Values

Returns the identifier, as an `int`.

# Examples

<div class="example">

<div class="title">

Example use of `posix_getpid`

</div>

```
<?php
echo posix_getpid(); //8805
?>

    
```

</div>

# See Also

`posix_kill`, POSIX man page GETPID(2)
