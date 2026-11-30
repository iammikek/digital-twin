<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/lstat.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

lstat

Gives information about a file or symbolic link

# Description

    array lstat(string $filename)

Gathers the statistics of the file or symbolic link named by `filename`.

# Parameters

`filename`  
Path to a file or a symbolic link.

# Return Values

See the manual page for `stat` for information on the structure of the array that `lstat` returns. This function is identical to the `stat` function except that if the `filename` parameter is a symbolic link, the status of the symbolic link is returned, not the status of the file pointed to by the symbolic link.

On failure, `false` is returned.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

Comparison of `stat` and `lstat`

</div>

```
<?php
symlink('uploads.php', 'uploads');

// Contrast information for uploads.php and uploads
array_diff(stat('uploads'), lstat('uploads'));
?>

    
```

Information that differs between the two files.

    Array
    (
        [ino] => 97236376
        [mode] => 33188
        [size] => 34
        [atime] => 1223580003
        [mtime] => 1223581848
        [ctime] => 1223581848
        [blocks] => 8
    )

        

</div>

# Notes

# See Also

`stat`
