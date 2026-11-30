<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/filemtime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

filemtime

Gets file modification time

# Description

    int filemtime(string $filename)

This function returns the time when the data blocks of a file were being written to, that is, the time when the content of the file was changed.

# Parameters

`filename`  
Path to the file.

# Return Values

Returns the time the file was last modified, . The time is returned as a Unix timestamp, which is suitable for the `date` function.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`filemtime` example

</div>

```
<?php
// outputs e.g.  somefile.txt was last modified: December 29 2002 22:16:23.

$filename = 'somefile.txt';
if (file_exists($filename)) {
    echo "$filename was last modified: " . date ("F d Y H:i:s.", filemtime($filename));
}
?>

    
```

</div>

# Notes

# See Also

`filectime`, `stat`, `touch`, `getlastmod`
