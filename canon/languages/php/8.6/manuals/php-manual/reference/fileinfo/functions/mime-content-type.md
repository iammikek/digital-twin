<!-- Source: PHP Documentation, php/doc-en, reference/fileinfo/functions/mime-content-type.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mime_content_type

Detect MIME Content-type for a file

# Description

    string mime_content_type(resource $filename)

Returns the MIME content type for a file as determined by using information from the `magic.mime` file.

# Parameters

`filename`  
Path to the tested file.

# Return Values

Returns the content type in MIME format, like `text/plain` or `application/octet-stream`, .

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`mime_content_type` Example

</div>

```
<?php
echo mime_content_type('php.gif') . "\n";
echo mime_content_type('test.php');
?>

   
```

    image/gif
    text/plain

       

</div>

# See Also

finfo_file

finfo_buffer
