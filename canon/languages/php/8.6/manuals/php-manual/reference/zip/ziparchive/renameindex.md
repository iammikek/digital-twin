<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/renameindex.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::renameIndex

Renames an entry defined by its index

# Description

    bool ZipArchive::renameIndex(int $index, string $new_name)

Renames an entry defined by its index.

# Parameters

`index`  
Index of the entry to rename.

`new_name`  
New name.

# Return Values

# Examples

<div class="example">

<div class="title">

Rename one entry

</div>

```
<?php
$zip = new ZipArchive;
$res = $zip->open('test.zip');
if ($res === TRUE) {
    $zip->renameIndex(2,'newname.txt');
    $zip->close();
} else {
    echo 'failed, code:' . $res;
}
?>

     
```

</div>
