<!-- Source: PHP Documentation, php/doc-en, reference/phar/PharFileInfo/getCompressedSize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PharFileInfo::getCompressedSize

Returns the actual size of the file (with compression) inside the Phar archive

# Description

    int PharFileInfo::getCompressedSize()

This returns the size of the file within the Phar archive. Uncompressed files will return the same value for getCompressedSize as they will with `filesize`

# Parameters

# Return Values

The size in bytes of the file within the Phar archive on disk.

# Examples

<div class="example">

<div class="title">

A `PharFileInfo::getCompressedSize` example

</div>

```
<?php
try {
    $p = new Phar('/path/to/my.phar', 0, 'my.phar');
    $p['myfile.txt'] = 'hi';
    $file = $p['myfile.txt'];
    echo $file->getCompressedSize();
} catch (Exception $e) {
    echo 'Write operations failed on my.phar: ', $e;
}
?>

    
```

    2

        

</div>

# See Also

`PharFileInfo::isCompressed`, `PharFileInfo::decompress`, `PharFileInfo::compress`, `Phar::canCompress`, `Phar::isCompressed`, `Phar::compress`, `Phar::decompress`, `Phar::getSupportedCompression`, `Phar::decompressFiles`, `Phar::compressFiles`
