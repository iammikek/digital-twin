<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/canCompress.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::canCompress

Returns whether phar extension supports compression using either zlib or bzip2

# Description

    bool Phar::canCompress([int $compression = 0])

This should be used to test whether compression is possible prior to loading a phar archive containing compressed files.

# Parameters

`compression`  
Either `Phar::GZ` or `Phar::BZ2` can be used to test whether compression is possible with a specific compression algorithm (zlib or bzip2).

# Return Values

`true` if compression/decompression is available, `false` if not.

# Examples

<div class="example">

<div class="title">

A `Phar::canCompress` example

</div>

```
<?php
if (Phar::canCompress()) {
    echo file_get_contents('phar://compressedphar.phar/internal/file.txt');
} else {
    echo 'no compression available';
}
?>

    
```

</div>

# See Also

`PharFileInfo::getCompressedSize`, `PharFileInfo::isCompressed`, `PharFileInfo::compress`, `PharFileInfo::decompress`, `Phar::isCompressed`, `Phar::compressFiles`, `Phar::decompressFiles`, `Phar::getSupportedCompression`, `Phar::convertToExecutable`, `Phar::convertToData`
