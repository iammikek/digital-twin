<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/deletename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::deleteName

Delete an entry in the archive using its name

# Description

    bool ZipArchive::deleteName(string $name)

Delete an entry in the archive using its name.

# Parameters

`name`  
Name of the entry to delete.

# Return Values

# Examples

<div class="example">

<div class="title">

Deleting a file and directory from an archive, using names

</div>

```
<?php
$zip = new ZipArchive;
if ($zip->open('test1.zip') === TRUE) {
    $zip->deleteName('testfromfile.php');
    $zip->deleteName('testDir/');
    $zip->close();
    echo 'ok';
} else {
    echo 'failed';
}
?>

     
```

</div>
