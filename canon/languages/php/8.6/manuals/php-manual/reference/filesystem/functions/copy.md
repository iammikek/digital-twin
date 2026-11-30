<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/copy.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

copy

Copies file

# Description

    bool copy(string $from, string $to, [resource $context = null])

Makes a copy of the file `from` to `to`.

If you wish to move a file, use the `rename` function.

# Parameters

`from`  
Path to the source file.

`to`  
The destination path. If `to` is a URL, the copy operation may fail if the wrapper does not support overwriting of existing files.

> [!WARNING]
> If the destination file already exists, it will be overwritten.

`context`  
A valid context resource created with `stream_context_create`.

# Return Values

# Examples

<div class="example">

<div class="title">

`copy` example

</div>

```
<?php
$file = 'example.txt';
$newfile = 'example.txt.bak';

if (!copy($file, $newfile)) {
    echo "failed to copy $file...\n";
}
?>

    
```

</div>

# See Also

`move_uploaded_file`, `rename`, The section of the manual about [handling file uploads](#features.file-upload)
