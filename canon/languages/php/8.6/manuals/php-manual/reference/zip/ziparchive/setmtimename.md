<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/setmtimename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::setMtimeName

Set the modification time of an entry defined by its name

# Description

    bool ZipArchive::setMtimeName(string $name, int $timestamp, [int $flags = 0])

Set the modification time of an entry defined by its name.

# Parameters

`name`  
Name of the entry.

`timestamp`  
The modification time (unix timestamp) of the file.

`flags`  
Optional flags, unused for now.

# Return Values

# Examples

This example creates a ZIP file archive `test.zip` and add the file `test.txt` with its modification date.

<div class="example">

<div class="title">

Archive a file

</div>

```
<?php
$zip = new ZipArchive();
if ($zip->open('test.zip', ZipArchive::CREATE) === TRUE) {
    $zip->addFile('text.txt');
    $zip->setMtimeName('text.txt', mktime(0,0,0,12,25,2019));
    $zip->close();
    echo "Ok\n";
} else {
    echo "KO\n";
}
?>

     
```

</div>

# Notes

> [!NOTE]
> This function is only available if built against libzip ≥ 1.0.0.

# See Also

ZipArchive::setMtimeIndex
