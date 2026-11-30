<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/is-executable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

is_executable

Tells whether the filename is executable

# Description

    bool is_executable(string $filename)

Tells whether the filename is executable.

# Parameters

`filename`  
Path to the file.

# Return Values

Returns `true` if the filename exists and is executable, or `false` on error. On POSIX systems, a file is executable if the executable bit of the file permissions is set. For Windows, see the note below.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`is_executable` example

</div>

```
<?php

$file = '/home/vincent/somefile.sh';

if (is_executable($file)) {
    echo $file.' is executable';
} else {
    echo $file.' is not executable';
}

?>

    
```

</div>

# Notes

> [!NOTE]
> On Windows, a file is considered executable, if it is a properly executable file as reported by the Win API `GetBinaryType()`; for BC reasons, files with a `.bat` or `.cmd` extension are also considered executable. Prior to PHP 7.4.0, any non-empty file with a `.exe` or `.com` extension was considered executable. Note that `PATHEXT` is irrelevant for `is_executable`.

# See Also

`is_file`, `is_link`
