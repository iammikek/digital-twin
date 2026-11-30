<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/is-link.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

is_link

Tells whether the filename is a symbolic link

# Description

    bool is_link(string $filename)

Tells whether the given file is a symbolic link.

# Parameters

`filename`  
Path to the file.

# Return Values

Returns `true` if the filename exists and is a symbolic link, `false` otherwise.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

Create and confirm if a file is a symbolic link

</div>

```
<?php
$link = 'uploads';

if (is_link($link)) {
    echo readlink($link);
} else {
    symlink('uploads.php', $link);
}
?>

    
```

</div>

# Notes

# See Also

`is_dir`, `is_file`, `readlink`, `symlink`
