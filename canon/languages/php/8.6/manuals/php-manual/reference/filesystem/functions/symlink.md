<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/symlink.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

symlink

Creates a symbolic link

# Description

    bool symlink(string $target, string $link)

`symlink` creates a symbolic link to the existing `target` with the specified name `link`.

# Parameters

`target`  
Target of the link.

`link`  
The link name.

# Return Values

# Errors/Exceptions

The function fails, and issues `E_WARNING`, if `link` already exists. On Windows, the function also fails, and issues `E_WARNING`, if `target` does not exist.

# Examples

<div class="example">

<div class="title">

Create a symbolic link

</div>

```
<?php
$target = 'uploads.php';
$link = 'uploads';
symlink($target, $link);

echo readlink($link);
?>

    
```

</div>

# See Also

`is_link`, `link`, `readlink`, `linkinfo`, `unlink`
