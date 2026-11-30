<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/setcompressionindex.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::setCompressionIndex

Set the compression method of an entry defined by its index

# Description

    bool ZipArchive::setCompressionIndex(int $index, int $method, [int $compflags = 0])

Set the compression method of an entry defined by its index.

# Parameters

`index`  
Index of the entry.

`method`  
The compression method, one of the `ZipArchive::CM_*` constants.

`compflags`  
Compression level.

# Return Values

# Examples

<div class="example">

<div class="title">

Add files with different compression methods to an archive

</div>

```
<?php
$zip = new ZipArchive;
$res = $zip->open('test.zip', ZipArchive::CREATE);
if ($res === TRUE) {
    $zip->addFromString('foo', 'Some text');
    $zip->addFromString('bar', 'Some other text');
    $zip->setCompressionIndex(0, ZipArchive::CM_STORE);
    $zip->setCompressionIndex(1, ZipArchive::CM_DEFLATE);
    $zip->close();
    echo 'ok';
} else {
    echo 'failed';
}
?>

     
```

</div>
