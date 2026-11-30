<!-- Source: PHP Documentation, php/doc-en, reference/xdiff/functions/xdiff-file-bdiff-size.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xdiff_file_bdiff_size

Read a size of file created by applying a binary diff

# Description

    int xdiff_file_bdiff_size(string $file)

Returns a size of a result file that would be created after applying binary patch from file `file` to the original file.

# Parameters

`file`  
The path to the binary patch created by `xdiff_string_bdiff` or `xdiff_string_rabdiff` function.

# Return Values

Returns the size of file that would be created.

# Examples

<div class="example">

<div class="title">

`xdiff_file_bdiff_size` example

</div>

The following code applies reads a size of file that would be created after applying a binary diff.

```
<?php
$length = xdiff_string_bdiff_size('file.bdiff');
echo "Resulting file will be $length bytes long";
?>

    
```

</div>

# See Also

`xdiff_file_bdiff`, `xdiff_file_rabdiff`, `xdiff_file_bpatch`
