<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/readlink.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

readlink

Returns the target of a symbolic link

# Description

    string readlink(string $path)

`readlink` does the same as the readlink C function.

# Parameters

`path`  
The symbolic link path.

# Return Values

Returns the contents of the symbolic link path or `false` on error.

> [!NOTE]
> The function fails if `path` is not a symlink, except on Windows, where the normalized path will be returned.

# Examples

<div class="example">

<div class="title">

`readlink` example

</div>

```
<?php

// output e.g. /boot/vmlinux-2.4.20-xfs
echo readlink('/vmlinuz');

?>

    
```

</div>

# See Also

`is_link`, `symlink`, `linkinfo`
