<!-- Source: PHP Documentation, php/doc-en, reference/xattr/functions/xattr-remove.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xattr_remove

Remove an extended attribute

# Description

    bool xattr_remove(string $filename, string $name, [int $flags = 0])

This function removes an extended attribute of a file.

# Parameters

`filename`  
The file from which we remove the attribute.

`name`  
The name of the attribute to remove.

`flags`  
|  |  |
|----|----|
| `XATTR_DONTFOLLOW` | Do not follow the symbolic link but operate on symbolic link itself. |
| `XATTR_ROOT` | Set attribute in root (trusted) namespace. Requires root privileges. |

Supported xattr flags

# Return Values

# Examples

<div class="example">

<div class="title">

Removes all extended attributes of a file

</div>

```
<?php
$file = 'some_file';
$attributes = xattr_list($file);

foreach ($attributes as $attr_name) {
    xattr_remove($file, $attr_name);
}
?>

    
```

</div>

# See Also

`xattr_list`, `xattr_set`, `xattr_get`
