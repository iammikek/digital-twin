<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/is-writable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

is_writable

Tells whether the filename is writable

# Description

    bool is_writable(string $filename)

Returns `true` if the `filename` exists and is writable. The filename argument may be a directory name allowing you to check if a directory is writable.

Keep in mind that PHP may be accessing the file as the user id that the web server runs as (often 'nobody').

# Parameters

`filename`  
The filename being checked.

# Return Values

Returns `true` if the `filename` exists and is writable.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`is_writable` example

</div>

```
<?php
$filename = 'test.txt';
if (is_writable($filename)) {
    echo 'The file is writable';
} else {
    echo 'The file is not writable';
}
?>

    
```

</div>

# Notes

# See Also

`is_readable`, `file_exists`, `fwrite`
