<!-- Source: PHP Documentation, php/doc-en, reference/xattr/functions/xattr-list.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xattr_list

Get a list of extended attributes

# Description

    array xattr_list(string $filename, [int $flags = 0])

This functions gets a list of names of extended attributes of a file.

# Parameters

`filename`  
The path of the file.

`flags`  
|  |  |
|----|----|
| `XATTR_DONTFOLLOW` | Do not follow the symbolic link but operate on symbolic link itself. |
| `XATTR_ROOT` | Set attribute in root (trusted) namespace. Requires root privileges. |

Supported xattr flags

# Return Values

This function returns an array with names of extended attributes.

# Examples

<div class="example">

<div class="title">

Prints names of all extended attributes of file

</div>

```
<?php
$file = 'some_file';
$root_attributes = xattr_list($file, XATTR_ROOT);
$user_attributes = xattr_list($file);

echo "Root attributes: \n";
foreach ($root_attributes as $attr_name) {
    printf("%s\n", $attr_name);
}

echo "\n User attributes: \n";
foreach ($user_attributes as $attr_name) {
    printf("%s\n", $attr_name);
}

?>

    
```

</div>

# See Also

`xattr_get`
