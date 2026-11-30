<!-- Source: PHP Documentation, php/doc-en, reference/zlib/functions/gzfile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gzfile

Read entire gz-file into an array

# Description

    array gzfile(string $filename, [bool $use_include_path = false])

This function is identical to `readgzfile`, except that it returns the file in an array.

# Parameters

`filename`  
The file name.

`use_include_path`  
If set to `true`, files in the [include_path](#ini.include-path) are searched for too.

# Return Values

An array containing the file, one line per cell, empty lines included, and with newlines still attached, .

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | `use_include_path` is now of type `bool`. Previously, it was of type `int`. |
| 8.5.0 | The default stream context (see `stream_context_set_default`) is now used when opening the file. Previously, it was ignored. |

# Examples

<div class="example">

<div class="title">

`gzfile` example

</div>

```
<?php
$lines = gzfile('somefile.gz');
foreach ($lines as $line) {
    echo $line;
}
?>

    
```

</div>

# See Also

`readgzfile`, `gzopen`
