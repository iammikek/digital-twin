<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/setexternalattributesname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::setExternalAttributesName

Set the external attributes of an entry defined by its name

# Description

    bool ZipArchive::setExternalAttributesName(string $name, int $opsys, int $attr, [int $flags = 0])

Set the external attributes of an entry defined by its name.

# Parameters

`name`  
Name of the entry.

`opsys`  
The operating system code defined by one of the ZipArchive::OPSYS\_ constants.

`attr`  
The external attributes. Value depends on operating system.

`flags`  
Optional flags. Currently unused.

# Return Values

# Examples

This example opens a ZIP file archive `test.zip` and add the file `test.txt` with its Unix rights as external attributes.

<div class="example">

<div class="title">

Archive a file, with its Unix rights

</div>

```
<?php
$zip = new ZipArchive();
$stat = stat($filename='test.txt');
if (is_array($stat) && $zip->open('test.zip', ZipArchive::CREATE) === TRUE) {
    $zip->addFile($filename);
    $zip->setExternalAttributesName($filename, ZipArchive::OPSYS_UNIX, $stat['mode'] << 16);
    $zip->close();
    echo "Ok\n";
} else {
    echo "KO\n";
}
?>

     
```

</div>
