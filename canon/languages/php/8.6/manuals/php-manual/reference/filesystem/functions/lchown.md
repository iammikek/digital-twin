<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/lchown.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

lchown

Changes user ownership of symlink

# Description

    bool lchown(string $filename, string $user)

Attempts to change the owner of the symlink `filename` to user `user`.

Only the superuser may change the owner of a symlink.

# Parameters

`filename`  
Path to the file.

`user`  
User name or number.

# Return Values

# Examples

<div class="example">

<div class="title">

Changing the owner of a symbolic link

</div>

```
<?php
$target = 'output.php';
$link = 'output.html';
symlink($target, $link);

lchown($link, 8);
?>

    
```

</div>

# Notes

# See Also

`chown`, `lchgrp`, `chgrp`, `chmod`
