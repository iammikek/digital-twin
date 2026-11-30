<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/isCompressed.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::isCompressed

Returns Phar::GZ or PHAR::BZ2 if the entire phar archive is compressed (.tar.gz/tar.bz and so on)

# Description

    int Phar::isCompressed()

Returns Phar::GZ or PHAR::BZ2 if the entire phar archive is compressed (.tar.gz/tar.bz and so on). Zip-based phar archives cannot be compressed as a file, and so this method will always return `false` if a zip-based phar archive is queried.

# Parameters

No parameters.

# Return Values

`Phar::GZ`, `Phar::BZ2` or `false`.

# Examples

<div class="example">

<div class="title">

A `Phar::isCompressed` example

</div>

```
<?php
try {
    $phar1 = new Phar('myphar.zip.phar');
    var_dump($phar1->isCompressed());
    $phar2 = new Phar('myuncompressed.tar.phar');
    var_dump($phar2->isCompressed());
    $phar3 = $phar2->compress(Phar::GZ);
    var_dump($phar3->isCompressed() == Phar::GZ);
} catch (Exception $e) {
}
?>

    
```

    bool(false)
    bool(false)
    bool(true)

        

</div>

# See Also

`PharFileInfo::getCompressedSize`, `PharFileInfo::isCompressed`, `PharFileInfo::decompress`, `PharFileInfo::compress`, `Phar::decompress`, `Phar::compress`, `Phar::canCompress`, `Phar::compressFiles`, `Phar::decompressFiles`, `Phar::getSupportedCompression`
