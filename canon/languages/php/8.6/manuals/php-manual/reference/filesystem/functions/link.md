<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/link.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

link

Create a hard link

# Description

    bool link(string $target, string $link)

`link` creates a hard link.

# Parameters

`target`  
Target of the link.

`link`  
The link name.

# Return Values

# Errors/Exceptions

The function fails, and issues `E_WARNING`, if `link` already exists, or if `target` does not exist.

# Examples

<div class="example">

<div class="title">

Creating a simple hard link

</div>

```
<?php
$target = 'source.ext'; // This is the file that already exists
$link = 'newfile.ext'; // This the filename that you want to link it to

link($target, $link);
?>

    
```

</div>

# Notes

# See Also

`symlink`, `readlink`, `linkinfo`, `unlink`
