<!-- Source: PHP Documentation, php/doc-en, reference/xattr/functions/xattr-supported.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xattr_supported

Check if filesystem supports extended attributes

# Description

    bool xattr_supported(string $filename, [int $flags = 0])

This functions checks if the filesystem holding the given file supports extended attributes. Read access to the file is required.

# Parameters

`filename`  
The path of the tested file.

`flags`  
|  |  |
|----|----|
| `XATTR_DONTFOLLOW` | Do not follow the symbolic link but operate on symbolic link itself. |

Supported xattr flags

# Return Values

This function returns `true` if filesystem supports extended attributes, `false` if it doesn't and `null` if it can't be determined (for example wrong path or lack of permissions to file).

# Examples

<div class="example">

<div class="title">

`xattr_supported` example

</div>

The following code checks if we can use extended attributes.

```
<?php
$file = 'some_file';

if (xattr_supported($file)) {
    /* ... make use of some xattr_* functions ... */
}

?>

    
```

</div>

# See Also

`xattr_get`, `xattr_list`
