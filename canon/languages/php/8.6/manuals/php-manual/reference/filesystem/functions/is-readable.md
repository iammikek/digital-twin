<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/is-readable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

is_readable

Tells whether a file exists and is readable

# Description

    bool is_readable(string $filename)

Tells whether a file exists and is readable.

# Parameters

`filename`  
Path to the file.

# Return Values

Returns `true` if the file or directory specified by `filename` exists and is readable, `false` otherwise.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`is_readable` example

</div>

```
<?php
$filename = 'test.txt';
if (is_readable($filename)) {
    echo 'The file is readable';
} else {
    echo 'The file is not readable';
}
?>

    
```

</div>

# Notes

Keep in mind that PHP may be accessing the file as the user id that the web server runs as (often 'nobody').

> [!NOTE]
> The check is done using the real UID/GID instead of the effective one.

This function may return `true` for directories. Use `is_dir` to distinguish file and directory.

# See Also

`is_writable`, `file_exists`, `fgets`
