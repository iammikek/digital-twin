<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/is-dir.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

is_dir

Tells whether the filename is a directory

# Description

    bool is_dir(string $filename)

Tells whether the given filename is a directory.

# Parameters

`filename`  
Path to the file. If `filename` is a relative filename, it will be checked relative to the current working directory. If `filename` is a symbolic or hard link then the link will be resolved and checked. If you have enabled [open_basedir](#ini.open-basedir) further restrictions may apply.

# Return Values

Returns `true` if the filename exists and is a directory, `false` otherwise.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`is_dir` example

</div>

```
<?php
var_dump(is_dir('a_file.txt'));
var_dump(is_dir('bogus_dir/abc'));

var_dump(is_dir('..')); //one dir up
?>

    
```

    bool(false)
    bool(false)
    bool(true)

        

</div>

# Notes

# See Also

`chdir`, `dir`, `opendir`, `is_file`, `is_link`
