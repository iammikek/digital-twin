<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-ctermid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_ctermid

Get path name of controlling terminal

# Description

    string posix_ctermid()

Generates a `string` which is the pathname for the current controlling terminal for the process. On error this will set errno, which can be checked using `posix_get_last_error`

# Parameters

# Return Values

Upon successful completion, returns `string` of the pathname to the current controlling terminal. Otherwise `false` is returned and errno is set, which can be checked with `posix_get_last_error`.

# Examples

<div class="example">

<div class="title">

`posix_ctermid` example

</div>

This example will display the path to the current TTY.

```
<?php
echo "I am running from ".posix_ctermid();
?>

    
```

</div>

# See Also

`posix_ttyname`, `posix_get_last_error`
