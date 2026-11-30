<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/addfromstring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::addFromString

Add a file to a ZIP archive using its contents

# Description

    bool ZipArchive::addFromString(string $name, string $content, [int $flags = ZipArchive::FL_OVERWRITE])

Add a file to a ZIP archive using its contents.

# Parameters

`name`  
The name of the entry to create.

`content`  
The contents to use to create the entry. It is used in a binary safe mode.

`flags`  
Bitmask consisting of `ZipArchive::FL_OVERWRITE`, `ZipArchive::FL_ENC_GUESS`, `ZipArchive::FL_ENC_UTF_8`, `ZipArchive::FL_ENC_CP437`. The behaviour of these constants is described on the [ZIP constants](#zip.constants) page.

# Return Values

# Changelog

| Version                | Description        |
|------------------------|--------------------|
| 8.0.0, PECL zip 1.18.0 | `flags` was added. |

# Examples

<div class="example">

<div class="title">

Add an entry to a new archive

</div>

```
<?php
$zip = new ZipArchive;
$res = $zip->open('test.zip', ZipArchive::CREATE);
if ($res === TRUE) {
    $zip->addFromString('test.txt', 'file content goes here');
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

Add file to a directory inside an archive

</div>

```
<?php
$zip = new ZipArchive;
if ($zip->open('test.zip') === TRUE) {
    $zip->addFromString('dir/test.txt', 'file content goes here');
    $zip->close();
    echo 'ok';
} else {
    echo 'failed';
}
?>

     
```

</div>
