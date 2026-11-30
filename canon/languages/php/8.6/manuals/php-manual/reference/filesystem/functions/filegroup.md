<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/filegroup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

filegroup

Gets file group

# Description

    int filegroup(string $filename)

Gets the file group. The group ID is returned in numerical format, use `posix_getgrgid` to resolve it to a group name.

# Parameters

`filename`  
Path to the file.

# Return Values

Returns the group ID of the file, or `false` if an error occurs. The group ID is returned in numerical format, use `posix_getgrgid` to resolve it to a group name. Upon failure, `false` is returned.

# Errors/Exceptions

Upon failure, an `E_WARNING` is emitted.

# Examples

<div class="example">

<div class="title">

Finding the group of a file

</div>

```
<?php
$filename = 'index.php';
print_r(posix_getgrgid(filegroup($filename)));
?>

    
```

</div>

# Notes

# See Also

`fileowner`, `posix_getgrgid`
