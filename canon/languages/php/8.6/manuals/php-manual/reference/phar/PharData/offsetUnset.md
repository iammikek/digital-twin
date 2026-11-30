<!-- Source: PHP Documentation, php/doc-en, reference/phar/PharData/offsetUnset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PharData::offsetUnset

Remove a file from a tar/zip archive

# Description

    void PharData::offsetUnset(string $localName)

This is an implementation of the ArrayAccess interface allowing direct manipulation of the contents of a tar/zip archive using array access brackets. offsetUnset is used for deleting an existing file, and is called by the `unset` language construct.

# Parameters

`localName`  
The filename (relative path) to modify in the tar/zip archive.

# Return Values

# Errors/Exceptions

Throws `PharException` if there are any problems flushing changes made to the tar/zip archive to disk.

# Examples

<div class="example">

<div class="title">

A `PharData::offsetUnset` example

</div>

```
<?php
$p = new PharData('/path/to/my.zip');
try {
    // deletes file.txt from my.zip by calling offsetUnset
    unset($p['file.txt']);
} catch (Exception $e) {
    echo 'Could not delete file.txt: ', $e;
}
?>

    
```

</div>

# See Also

`Phar::offsetUnset`
