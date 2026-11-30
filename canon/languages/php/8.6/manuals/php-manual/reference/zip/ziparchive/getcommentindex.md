<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/getcommentindex.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::getCommentIndex

Returns the comment of an entry using the entry index

# Description

    string ZipArchive::getCommentIndex(int $index, [int $flags = 0])

Returns the comment of an entry using the entry index.

# Parameters

`index`  
Index of the entry

`flags`  
If flags is set to `ZipArchive::FL_UNCHANGED`, the original unchanged comment is returned.

# Return Values

Returns the comment on success.

# Examples

<div class="example">

<div class="title">

Dump an entry comment

</div>

```
<?php
$zip = new ZipArchive;
$res = $zip->open('test1.zip');
if ($res === TRUE) {
    var_dump($zip->getCommentIndex(1));
} else {
    echo 'failed, code:' . $res;
}
?>

     
```

</div>
