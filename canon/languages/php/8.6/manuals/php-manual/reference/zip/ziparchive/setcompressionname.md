<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/setcompressionname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::setCompressionName

Set the compression method of an entry defined by its name

# Description

    bool ZipArchive::setCompressionName(string $name, int $method, [int $compflags = 0])

Set the compression method of an entry defined by its name.

# Parameters

`name`  
Name of the entry.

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
    $zip->setCompressionName('foo', ZipArchive::CM_STORE);
    $zip->setCompressionName('bar', ZipArchive::CM_DEFLATE);
    $zip->close();
    echo 'ok';
} else {
    echo 'failed';
}
?>

     
```

</div>

<div class="example">

<div class="title">

Add file and set compression method

</div>

```
<?php
$zip = new ZipArchive;
$res = $zip->open('test.zip', ZipArchive::CREATE);
if ($res === TRUE) {
    $zip->addFile('foo.jpg', 'bar.jpg');
    $zip->setCompressionName('bar.jpg', ZipArchive::CM_XZ);
    $zip->close();
    echo 'ok';
} else {
    echo 'failed';
}
?>

     
```

</div>
