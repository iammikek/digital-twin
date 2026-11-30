<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/fileinode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fileinode

Gets file inode

# Description

    int fileinode(string $filename)

Gets the file inode.

# Parameters

`filename`  
Path to the file.

# Return Values

Returns the inode number of the file, .

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

Comparing the inode of a file with the current file

</div>

```
<?php
$filename = 'index.php';
if (getmyinode() == fileinode($filename)) {
    echo 'You are checking the current file.';
}
?>

    
```

</div>

# Notes

# See Also

`getmyinode`, `stat`
