<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/file-exists.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

file_exists

Checks whether a file or directory exists

# Description

    bool file_exists(string $filename)

Checks whether a file or directory exists.

# Parameters

`filename`  
Path to the file or directory.

On windows, use `//computername/share/filename` or `\\computername\share\filename` to check files on network shares.

# Return Values

Returns `true` if the file or directory specified by `filename` exists; `false` otherwise.

> [!NOTE]
> This function will return `false` for symlinks pointing to non-existing files.

> [!NOTE]
> The check is done using the real UID/GID instead of the effective one.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

Testing whether a file exists

</div>

```
<?php
$filename = '/path/to/foo.txt';

if (file_exists($filename)) {
    echo "The file $filename exists";
} else {
    echo "The file $filename does not exist";
}
?>

    
```

</div>

# Notes

# See Also

`is_readable`, `is_writable`, `is_file`, `file`, `SplFileInfo`
