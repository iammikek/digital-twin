<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/setarchivecomment.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::setArchiveComment

Set the comment of a ZIP archive

# Description

    bool ZipArchive::setArchiveComment(string $comment)

Set the comment of a ZIP archive.

# Parameters

`comment`  
The contents of the comment.

# Return Values

# Examples

<div class="example">

<div class="title">

Create an archive and set a comment

</div>

```
<?php
$zip = new ZipArchive;
$res = $zip->open('test.zip', ZipArchive::CREATE);
if ($res === TRUE) {
    $zip->addFromString('test.txt', 'file content goes here');
    $zip->setArchiveComment('new archive comment');
    $zip->close();
    echo 'ok';
} else {
    echo 'failed';
}
?>

     
```

</div>
