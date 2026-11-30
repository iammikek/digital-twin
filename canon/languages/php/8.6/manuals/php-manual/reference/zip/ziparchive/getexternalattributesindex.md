<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/getexternalattributesindex.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::getExternalAttributesIndex

Retrieve the external attributes of an entry defined by its index

# Description

    bool ZipArchive::getExternalAttributesIndex(int $index, int $opsys, int $attr, [int $flags = 0])

Retrieve the external attributes of an entry defined by its index.

# Parameters

`index`  
Index of the entry.

`opsys`  
On success, receive the operating system code defined by one of the ZipArchive::OPSYS\_ constants.

`attr`  
On success, receive the external attributes. Value depends on operating system.

`flags`  
If flags is set to `ZipArchive::FL_UNCHANGED`, the original unchanged attributes are returned.

# Return Values

# Examples

This example extract all the entries of a ZIP archive `test.zip` and set the Unix rights from external attributes.

<div id="ziparchive.getexternalattributesindex.examples.perms" class="example">

<div class="title">

Extract all entries with Unix rights

</div>

```
<?php
$zip = new ZipArchive();
if ($zip->open('test.zip') === TRUE) {
    for ($idx=0 ; $s = $zip->statIndex($idx) ; $idx++) {
        if ($zip->extractTo('.', $s['name'])) {
            if ($zip->getExternalAttributesIndex($idx, $opsys, $attr) 
                && $opsys==ZipArchive::OPSYS_UNIX) {
               chmod($s['name'], ($attr >> 16) & 0777);
            }
        }
    }
    $zip->close();
    echo "Ok\n";
} else {
    echo "KO\n";
}
?>

     
```

</div>
