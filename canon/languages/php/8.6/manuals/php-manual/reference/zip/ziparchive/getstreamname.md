<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/getstreamname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::getStreamName

Get a file handler to the entry defined by its name (read only)

# Description

    resource ZipArchive::getStreamName(string $name, [int $flags = 0])

Get a file handler to the entry defined by its name. For now, it only supports read operations.

# Parameters

`name`  
The name of the entry to use.

`flags`  
If flags is set to `ZipArchive::FL_UNCHANGED`, the original unchanged stream is returned.

# Return Values

Returns a file pointer (resource) on success.

# Examples

<div class="example">

<div class="title">

Get the entry contents with `fread` and store it

</div>

```
<?php
$contents = '';
$z = new ZipArchive();
if ($z->open('test.zip')) {
    $fp = $z->getStreamName('test', ZipArchive::FL_UNCHANGED);
    if(!$fp) die($z->getStatusString());

    echo stream_get_contents($fp);

    fclose($fp);
}
?>

     
```

</div>

# See Also

ZipArchive::getStreamIndex
