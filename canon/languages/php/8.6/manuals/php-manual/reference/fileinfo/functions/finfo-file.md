<!-- Source: PHP Documentation, php/doc-en, reference/fileinfo/functions/finfo-file.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

finfo_file

finfo::file

Return information about a file

# Description

    string finfo_file(finfo $finfo, string $filename, [int $flags = FILEINFO_NONE], [resource $context = null])

    string finfo::file(string $filename, [int $flags = FILEINFO_NONE], [resource $context = null])

This function is used to get information about a file.

# Parameters

`finfo`  

`filename`  
Name of a file to be checked.

`flags`  
One or disjunction of more [Fileinfo constants](#fileinfo.constants).

`context`  
For a description of `contexts`, refer to [???](#ref.stream).

# Return Values

Returns a textual description of the contents of the `filename` argument, or `false` if an error occurred.

# Errors/Exceptions

Throws a ValueError if `filename` contains any null bytes. Prior to PHP 8.5.0, a TypeError was thrown instead.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | A ValueError is now thrown instead of a TypeError when `filename` contains null bytes. |
| 8.0.0 | `context` is nullable now. |

# Examples

<div class="example">

<div class="title">

A `finfo_file` example

</div>

```
<?php
$finfo = finfo_open(FILEINFO_MIME_TYPE); // return mime type aka mimetype extension
foreach (glob("*") as $filename) {
    echo finfo_file($finfo, $filename) . "\n";
}
finfo_close($finfo);
?>

   
```

    text/html
    image/gif
    application/vnd.ms-excel

       

</div>

# See Also

finfo_buffer
