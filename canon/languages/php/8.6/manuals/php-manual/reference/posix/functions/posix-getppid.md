<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-getppid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_getppid

Return the parent process identifier

# Description

    int posix_getppid()

Return the process identifier of the parent process of the current process.

# Parameters

# Return Values

Returns the identifier, as an `int`.

# Examples

<div class="example">

<div class="title">

Example use of `posix_getppid`

</div>

```
<?php
echo posix_getppid(); //8259
?>

    
```

</div>
