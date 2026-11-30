<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/setcommentname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::setCommentName

Set the comment of an entry defined by its name

# Description

    bool ZipArchive::setCommentName(string $name, string $comment)

Set the comment of an entry defined by its name.

# Parameters

`name`  
Name of the entry.

`comment`  
The contents of the comment.

# Return Values

# Examples

<div class="example">

<div class="title">

Open an archive and set a comment for an entry

</div>

```
<?php
$zip = new ZipArchive;
$res = $zip->open('test.zip');
if ($res === TRUE) {
    $zip->setCommentName('entry1.txt', 'new entry comment');
    $zip->close();
    echo 'ok';
} else {
    echo 'failed';
}
?>

     
```

</div>
