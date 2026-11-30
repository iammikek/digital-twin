<!-- Source: PHP Documentation, php/doc-en, reference/xattr/functions/xattr-get.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xattr_get

Get an extended attribute

# Description

    string xattr_get(string $filename, string $name, [int $flags = 0])

This function gets the value of an extended attribute of a file.

# Parameters

`filename`  
The file from which we get the attribute.

`name`  
The name of the attribute.

`flags`  
|  |  |
|----|----|
| `XATTR_DONTFOLLOW` | Do not follow the symbolic link but operate on symbolic link itself. |
| `XATTR_ROOT` | Set attribute in root (trusted) namespace. Requires root privileges. |

Supported xattr flags

# Return Values

Returns a string containing the value or `false` if the attribute doesn't exist.

# Examples

<div class="example">

<div class="title">

Checks if system administrator has signed the file

</div>

```
<?php
$file = '/usr/local/sbin/some_binary';
$signature = xattr_get($file, 'Root signature', XATTR_ROOT);

/* ... check if $signature is valid ... */

?>

    
```

</div>

# See Also

`xattr_list`, `xattr_set`, `xattr_remove`
