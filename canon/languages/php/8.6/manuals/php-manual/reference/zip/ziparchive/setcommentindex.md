<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/setcommentindex.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::setCommentIndex

Set the comment of an entry defined by its index

# Description

    bool ZipArchive::setCommentIndex(int $index, string $comment)

Set the comment of an entry defined by its index.

# Parameters

`index`  
Index of the entry.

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
    $zip->setCommentIndex(2, 'new entry comment');
    $zip->close();
    echo 'ok';
} else {
    echo 'failed';
}
?>

     
```

</div>
