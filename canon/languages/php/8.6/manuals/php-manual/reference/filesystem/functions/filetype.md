<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/filetype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

filetype

Gets file type

# Description

    string filetype(string $filename)

Returns the type of the given file.

# Parameters

`filename`  
Path to the file.

# Return Values

Returns the type of the file. Possible values are fifo, char, dir, block, link, file, socket and unknown.

Returns `false` if an error occurs. `filetype` will also produce an `E_NOTICE` message if the stat call fails or if the file type is unknown.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`filetype` example

</div>

```
<?php

echo filetype('/etc/passwd');
echo "\n";
echo filetype('/etc/');

?>

    
```

    file
    dir

        

</div>

# Notes

# See Also

`is_dir`, `is_file`, `is_link`, `file_exists`, `mime_content_type`, `pathinfo`, `stat`
