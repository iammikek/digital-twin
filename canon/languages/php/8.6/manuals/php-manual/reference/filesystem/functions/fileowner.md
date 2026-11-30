<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/fileowner.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fileowner

Gets file owner

# Description

    int fileowner(string $filename)

Gets the file owner.

# Parameters

`filename`  
Path to the file.

# Return Values

Returns the user ID of the owner of the file, . The user ID is returned in numerical format, use `posix_getpwuid` to resolve it to a username.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

Finding the owner of a file

</div>

```
<?php
$filename = 'index.php';
print_r(posix_getpwuid(fileowner($filename)));
?>

    
```

</div>

# Notes

# See Also

`filegroup`, `stat`, `posix_getpwuid`
