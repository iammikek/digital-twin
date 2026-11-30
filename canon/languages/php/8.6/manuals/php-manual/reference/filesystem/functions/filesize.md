<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/filesize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

filesize

Gets file size

# Description

    int filesize(string $filename)

Gets the size for the given file.

# Parameters

`filename`  
Path to the file.

# Return Values

Returns the size of the file in bytes, or `false` (and generates an error of level `E_WARNING`) in case of an error.

If `filename` is a symbolic link, the size of the target is returned. If the target does not exist, `false` is returned and an `E_WARNING` is emitted. To obtain the size of the symbolic link itself, use the `size` element of the array returned by `lstat`.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`filesize` example

</div>

```
<?php

// outputs e.g.  somefile.txt: 1024 bytes

$filename = 'somefile.txt';
echo $filename . ': ' . filesize($filename) . ' bytes';

?>

    
```

</div>

# Notes

# See Also

`file_exists`, `lstat`
