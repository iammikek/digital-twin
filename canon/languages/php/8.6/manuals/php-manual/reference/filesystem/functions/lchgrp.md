<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/lchgrp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

lchgrp

Changes group ownership of symlink

# Description

    bool lchgrp(string $filename, string $group)

Attempts to change the group of the symlink `filename` to `group`.

Only the superuser may change the group of a symlink arbitrarily; other users may change the group of a symlink to any group of which that user is a member.

# Parameters

`filename`  
Path to the symlink.

`group`  
The group specified by name or number.

# Return Values

# Examples

<div class="example">

<div class="title">

Changing the group of a symbolic link

</div>

```
<?php
$target = 'output.php';
$link = 'output.html';
symlink($target, $link);

lchgrp($link, 8);
?>

    
```

</div>

# Notes

# See Also

`chgrp`, `lchown`, `chown`, `chmod`
