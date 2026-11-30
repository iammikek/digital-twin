<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/renamename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::renameName

Renames an entry defined by its name

# Description

    bool ZipArchive::renameName(string $name, string $new_name)

Renames an entry defined by its name.

# Parameters

`name`  
Name of the entry to rename.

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
    $zip->renameName('currentname.txt','newname.txt');
    $zip->close();
} else {
    echo 'failed, code:' . $res;
}
?>

     
```

</div>
