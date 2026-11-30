<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/getnameindex.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::getNameIndex

Returns the name of an entry using its index

# Description

    string ZipArchive::getNameIndex(int $index, [int $flags = 0])

Returns the name of an entry using its index.

# Parameters

`index`  
Index of the entry.

`flags`  
If flags is set to `ZipArchive::FL_UNCHANGED`, the original unchanged name is returned.

# Return Values

Returns the name on success.

# Examples

<div class="example">

<div class="title">

`ZipArchive::getNameIndex` example

</div>

```
<?php
if ($zip->open('test.zip') == TRUE) {
 for ($i = 0; $i < $zip->numFiles; $i++) {
     $filename = $zip->getNameIndex($i);
     // ...
 }
}
?>

    
```

</div>
