<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/getarchivecomment.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::getArchiveComment

Returns the Zip archive comment

# Description

    string ZipArchive::getArchiveComment([int $flags = 0])

Returns the Zip archive comment.

# Parameters

`flags`  
If flags is set to `ZipArchive::FL_UNCHANGED`, the original unchanged comment is returned.

# Return Values

Returns the Zip archive comment.

# Examples

<div class="example">

<div class="title">

Dump an archive comment

</div>

```
<?php
$zip = new ZipArchive;
$res = $zip->open('test_with_comment.zip');
if ($res === TRUE) {
    var_dump($zip->getArchiveComment());
    /* Or using the archive property */
    var_dump($zip->comment);
} else {
    echo 'failed, code:' . $res;
}
?>

   
```

</div>
