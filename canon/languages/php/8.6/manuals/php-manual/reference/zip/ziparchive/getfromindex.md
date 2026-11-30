<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/getfromindex.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::getFromIndex

Returns the entry contents using its index

# Description

    string ZipArchive::getFromIndex(int $index, [int $len = 0], [int $flags = 0])

Returns the entry contents using its index.

# Parameters

`index`  
Index of the entry

`len`  
The length to be read from the entry. If `0`, then the entire entry is read.

`flags`  
The flags to use to open the archive. the following values may be ORed to it.

- `ZipArchive::FL_UNCHANGED`

- `ZipArchive::FL_COMPRESSED`

# Return Values

Returns the contents of the entry on success.

# Examples

<div class="example">

<div class="title">

Get the file contents

</div>

```
<?php
$zip = new ZipArchive;
if ($zip->open('test.zip') === TRUE) {
    echo $zip->getFromIndex(2);
    $zip->close();
} else {
    echo 'failed';
}
?>

     
```

</div>

# See Also

ZipArchive::getFromName
