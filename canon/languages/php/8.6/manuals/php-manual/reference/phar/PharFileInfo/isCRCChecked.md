<!-- Source: PHP Documentation, php/doc-en, reference/phar/PharFileInfo/isCRCChecked.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PharFileInfo::isCRCChecked

Returns whether file entry has had its CRC verified

# Description

    bool PharFileInfo::isCRCChecked()

This returns whether a file within a Phar archive has had its CRC verified.

# Parameters

# Return Values

`true` if the file has had its CRC verified, `false` if not.

# Examples

<div class="example">

<div class="title">

A `PharFileInfo::isCRCChecked` example

</div>

```
<?php
try {
    $p = new Phar('/path/to/my.phar', 0, 'my.phar');
    $p['myfile.txt'] = 'hi';
    $file = $p['myfile.txt'];
    var_dump($file->isCRCChecked());
} catch (Exception $e) {
    echo 'Create/modify operations failed on my.phar: ', $e;
}
?>

    
```

    bool(true)

        

</div>
