<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/filectime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

filectime

Gets inode change time of file

# Description

    int filectime(string $filename)

Gets the inode change time of a file.

# Parameters

`filename`  
Path to the file.

# Return Values

Returns the time the file was last changed, . The time is returned as a Unix timestamp.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

A `filectime` example

</div>

```
<?php

// outputs e.g.  somefile.txt was last changed: December 29 2002 22:16:23.

$filename = 'somefile.txt';
if (file_exists($filename)) {
    echo "$filename was last changed: " . date("F d Y H:i:s.", filectime($filename));
}

?>

    
```

</div>

# Notes

> [!NOTE]
> Note: In most Unix filesystems, a file is considered changed when its inode data is changed; that is, when the permissions, owner, group, or other metadata from the inode is updated. See also `filemtime` (which is what you want to use when you want to create "Last Modified" footers on web pages) and `fileatime`.

> [!NOTE]
> Note also that in some Unix texts the ctime of a file is referred to as being the creation time of the file. This is wrong. There is no creation time for Unix files in most Unix filesystems.

# See Also

`filemtime`
