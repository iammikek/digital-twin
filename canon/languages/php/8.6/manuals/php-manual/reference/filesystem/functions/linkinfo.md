<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/linkinfo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

linkinfo

Gets information about a link

# Description

    int linkinfo(string $path)

Gets information about a link.

This function is used to verify if a link (pointed to by `path`) really exists (using the same method as the S_ISLNK macro defined in `stat.h`).

# Parameters

`path`  
Path to the link.

# Return Values

`linkinfo` returns the `st_dev` field of the Unix C stat structure returned by the `lstat` system call. Returns a non-negative integer on success, -1 in case the link was not found, or `false` if an open.base_dir violation occurs.

# Examples

<div class="example">

<div class="title">

`linkinfo` example

</div>

```
<?php

echo linkinfo('/vmlinuz'); // 835

?>

    
```

</div>

# See Also

`symlink`, `link`, `readlink`
