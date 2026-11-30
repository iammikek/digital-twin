<!-- Source: PHP Documentation, php/doc-en, reference/phar/PharFileInfo/getCRC32.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PharFileInfo::getCRC32

Returns CRC32 code or throws an exception if CRC has not been verified

# Description

    int PharFileInfo::getCRC32()

This returns the `crc32` checksum of the file within the Phar archive.

# Parameters

# Return Values

The `crc32` checksum of the file within the Phar archive.

# Errors/Exceptions

Throws `BadMethodCallException` if the file has not yet had its CRC32 verified. This should be impossible with normal use, as the CRC is verified upon opening the file for reading or writing.

# Examples

<div class="example">

<div class="title">

A `PharFileInfo::getCRC32` example

</div>

```
<?php
try {
    $p = new Phar('/path/to/my.phar', 0, 'my.phar');
    $p['myfile.txt'] = 'hi';
    $file = $p['myfile.txt'];
    echo $file->getCRC32();
} catch (Exception $e) {
    echo 'Write operations on my.phar.phar failed: ', $e;
}
?>

    
```

    3633523372

        

</div>
