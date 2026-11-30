<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/extractto.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::extractTo

Extract the archive contents

# Description

    bool ZipArchive::extractTo(string $pathto, [array $files = null])

Extract the complete archive or the given files to the specified destination.

> [!WARNING]
> The default permissions for extracted files and directories give the widest possible access. This can be restricted by setting the current umask, which can be changed using `umask`.
>
> For security reasons, the original permissions are not restored. For an example of how to restore them, see the [code sample](#ziparchive.getexternalattributesindex.examples.perms) on the ZipArchive::getExternalAttributesIndex page.

# Parameters

`pathto`  
Location where to extract the files.

`files`  
The entries to extract. It accepts either a single entry name or an array of names.

# Return Values

# Examples

<div class="example">

<div class="title">

Extract all entries

</div>

```
<?php
$zip = new ZipArchive;
if ($zip->open('test.zip') === TRUE) {
    $zip->extractTo('/my/destination/dir/');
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

Extract two entries

</div>

```
<?php
$zip = new ZipArchive;
$res = $zip->open('test_im.zip');
if ($res === TRUE) {
    $zip->extractTo('/my/destination/dir/', array('pear_item.gif', 'testfromfile.php'));
    $zip->close();
    echo 'ok';
} else {
    echo 'failed';
}
?>

     
```

</div>

# Notes
