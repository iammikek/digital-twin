<!-- Source: PHP Documentation, php/doc-en, reference/fileinfo/functions/finfo-buffer.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

finfo_buffer

finfo::buffer

Return information about a string buffer

# Description

    string finfo_buffer(finfo $finfo, string $string, [int $flags = FILEINFO_NONE], [resource $context = null])

    string finfo::buffer(string $string, [int $flags = FILEINFO_NONE], [resource $context = null])

This function is used to get information about binary data in a string.

# Parameters

`finfo`  

`string`  
Content of a file to be checked.

`flags`  
One or disjunction of more [Fileinfo constants](#fileinfo.constants).

`context`  

# Return Values

Returns a textual description of the `string` argument, or `false` if an error occurred.

# Changelog

| Version | Description                                                   |
|---------|---------------------------------------------------------------|
| 8.5.0   | The `context` parameter has been deprecated as it is ignored. |
| 8.0.0   | `context` is nullable now.                                    |

# Examples

<div class="example">

<div class="title">

A `finfo_buffer` example

</div>

```
<?php
$finfo = new finfo(FILEINFO_MIME);
echo $finfo->buffer($_POST["script"]) . "\n";
?>

   
```

    application/x-sh; charset=us-ascii

       

</div>

# See Also

finfo_file
