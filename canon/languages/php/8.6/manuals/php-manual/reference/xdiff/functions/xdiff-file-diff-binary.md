<!-- Source: PHP Documentation, php/doc-en, reference/xdiff/functions/xdiff-file-diff-binary.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xdiff_file_diff_binary

Alias of

xdiff_file_bdiff

# Description

    bool xdiff_file_diff_binary(string $old_file, string $new_file, string $dest)

Makes a binary diff of two files and stores the result in a patch file. This function works with both text and binary files. Resulting patch file can be later applied using `xdiff_file_bpatch`.

Starting with version 1.5.0 this function is an alias of `xdiff_file_bdiff`.

# Parameters

`old_file`  
Path to the first file. This file acts as "old" file.

`new_file`  
Path to the second file. This file acts as "new" file.

`dest`  
Path of the resulting patch file. Resulting file contains differences between "old" and "new" files. It is in binary format and is human-unreadable.

# Return Values

# Examples

<div class="example">

<div class="title">

`xdiff_file_diff_binary` example

</div>

The following code makes binary diff of two archives.

```
<?php
$old_version = 'my_script_1.0.tgz';
$new_version = 'my_script_1.1.tgz';

xdiff_file_diff_binary($old_version, $new_version, 'my_script.bdiff');
?>

    
```

</div>

# Notes

> [!NOTE]
> Both files will be loaded into memory so ensure that your memory_limit is set high enough.

# See Also

`xdiff_file_bdiff`, `xdiff_file_bpatch`
