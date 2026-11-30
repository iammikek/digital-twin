<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/readfile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

readfile

Outputs a file

# Description

    int readfile(string $filename, [bool $use_include_path = false], [resource $context = null])

Reads a file and writes it to the output buffer.

# Parameters

`filename`  
The filename being read.

`use_include_path`  
You can use the optional second parameter and set it to `true`, if you want to search for the file in the [include_path](#ini.include-path), too.

`context`  

# Return Values

Returns the number of bytes read from the file on success,

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

Forcing a download using `readfile`

</div>

```
<?php
$file = 'monkey.gif';

if (file_exists($file)) {
    header('Content-Description: File Transfer');
    header('Content-Type: application/octet-stream');
    header('Content-Disposition: attachment; filename="'.basename($file).'"');
    header('Expires: 0');
    header('Cache-Control: must-revalidate');
    header('Pragma: public');
    header('Content-Length: ' . filesize($file));
    readfile($file);
    exit;
}
?>

    
```

![Open / Save dialogue](en/reference/filesystem/figures/readfile.png)

</div>

# Notes

> [!NOTE]
> `readfile` will not present any memory issues, even when sending large files, on its own. If you encounter an out of memory error ensure that output buffering is off with `ob_get_level`.

# See Also

`fpassthru`, `file`, `fopen`, `include`, `require`, `virtual`, `file_get_contents`, [???](#wrappers)
