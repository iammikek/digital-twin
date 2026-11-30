<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/getcommentname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::getCommentName

Returns the comment of an entry using the entry name

# Description

    string ZipArchive::getCommentName(string $name, [int $flags = 0])

Returns the comment of an entry using the entry name.

# Parameters

`name`  
Name of the entry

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
    var_dump($zip->getCommentName('test/entry1.txt'));
} else {
    echo 'failed, code:' . $res;
}
?>

     
```

</div>
