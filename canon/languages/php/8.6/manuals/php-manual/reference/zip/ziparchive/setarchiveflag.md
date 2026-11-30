<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/setarchiveflag.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::setArchiveFlag

Set a global flag of a ZIP archive

# Description

    bool ZipArchive::setArchiveFlag(int $flag, int $value)

Set a global flag of a ZIP archive.

# Parameters

`flag`  
The global flag to change, among `AFL_*` constants.

- `ZipArchive::AFL_WANT_TORRENTZIP`

- `ZipArchive::AFL_CREATE_OR_KEEP_FILE_FOR_EMPTY_ARCHIVE`

`value`  
The new value of the flag.

# Return Values

# Examples

<div class="example">

<div class="title">

Create a torrentzip archive

</div>

```
<?php
$zip = new ZipArchive;
$res = $zip->open('test.zip', ZipArchive::CREATE);
if ($res === TRUE) {
    $zip->setArchiveFlag(ZipArchive::AFL_WANT_TORRENTZIP, 1);
    $zip->addFromString('test.txt', 'file content goes here');
    $zip->close();
    echo 'ok';
} else {
    echo 'failed';
}
?>

     
```

</div>

# See Also

ZipArchive::getArchiveFlag
