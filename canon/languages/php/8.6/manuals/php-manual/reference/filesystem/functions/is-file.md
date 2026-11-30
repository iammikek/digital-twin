<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/is-file.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

is_file

Tells whether the filename is a regular file

# Description

    bool is_file(string $filename)

Tells whether the given file is a regular file. If `filename` is a symbolic link, it will resolve the symlink and will give information about the referred file.

# Parameters

`filename`  
Path to the file.

# Return Values

Returns `true` if the filename exists and is a regular file, `false` otherwise.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`is_file` example

</div>

```
<?php
var_dump(is_file('a_file.txt')) . "\n";
var_dump(is_file('/usr/bin/')) . "\n";
?>

    
```

    bool(true)
    bool(false)

        

</div>

# Notes

# See Also

`is_dir`, `is_link`, `SplFileInfo`
