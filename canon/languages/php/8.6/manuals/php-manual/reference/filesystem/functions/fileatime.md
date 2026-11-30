<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/fileatime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fileatime

Gets last access time of file

# Description

    int fileatime(string $filename)

Gets the last access time of the given file.

# Parameters

`filename`  
Path to the file.

# Return Values

Returns the time the file was last accessed, . The time is returned as a Unix timestamp.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`fileatime` example

</div>

```
<?php

// outputs e.g.  somefile.txt was last accessed: December 29 2002 22:16:23.

$filename = 'somefile.txt';
if (file_exists($filename)) {
    echo "$filename was last accessed: " . date("F d Y H:i:s.", fileatime($filename));
}

?>

    
```

</div>

# Notes

> [!NOTE]
> The atime of a file is supposed to change whenever the data blocks of a file are being read. This can be costly performance-wise when an application regularly accesses a very large number of files or directories.
>
> Some Unix filesystems can be mounted with atime updates disabled to increase the performance of such applications; USENET news spools are a common example. On such filesystems this function will be useless.

# See Also

`filemtime`, `fileinode`, `date`
