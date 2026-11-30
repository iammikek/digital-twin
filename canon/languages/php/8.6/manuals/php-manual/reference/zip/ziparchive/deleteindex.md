<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/deleteindex.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::deleteIndex

Delete an entry in the archive using its index

# Description

    bool ZipArchive::deleteIndex(int $index)

Delete an entry in the archive using its index.

# Parameters

`index`  
Index of the entry to delete.

# Return Values

# Examples

<div class="example">

<div class="title">

Delete file from archive using its index

</div>

```
<?php
$zip = new ZipArchive;
if ($zip->open('test.zip') === TRUE) {
    $zip->deleteIndex(2);
    $zip->close();
    echo 'ok';
} else {
    echo 'failed';
}
?>

     
```

</div>
