<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/getstreamindex.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::getStreamIndex

Get a file handler to the entry defined by its index (read only)

# Description

    resource ZipArchive::getStreamIndex(int $index, [int $flags = 0])

Get a file handler to the entry defined by its index. For now, it only supports read operations.

# Parameters

`index`  
Index of the entry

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
    $fp = $z->getStreamIndex(1, ZipArchive::FL_UNCHANGED);
    if(!$fp) die($z->getStatusString());

    echo stream_get_contents($fp);

    fclose($fp);
}
?>

     
```

</div>

# See Also

ZipArchive::getStreamName
