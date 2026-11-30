<!-- Source: PHP Documentation, php/doc-en, reference/phar/PharFileInfo/getPharFlags.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PharFileInfo::getPharFlags

Returns the Phar file entry flags

# Description

    int PharFileInfo::getPharFlags()

This returns the flags set in the manifest for a Phar. This will always return `0` in the current implementation.

# Parameters

# Return Values

The Phar flags (always `0` in the current implementation)

# Examples

<div class="example">

<div class="title">

A `PharFileInfo::getPharFlags` example

</div>

```
<?php
try {
    $p = new Phar('/path/to/my.phar', 0, 'my.phar');
    $p['myfile.txt'] = 'hi';
    $file = $p['myfile.txt'];
    var_dump($file->getPharFlags());
} catch (Exception $e) {
    echo 'Could not create/modify my.phar: ', $e;
}
?>

    
```

    int(0)

        

</div>
