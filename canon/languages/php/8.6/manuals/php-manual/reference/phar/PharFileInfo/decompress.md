<!-- Source: PHP Documentation, php/doc-en, reference/phar/PharFileInfo/decompress.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PharFileInfo::decompress

Decompresses the current Phar entry within the phar

# Description

    true PharFileInfo::decompress()

This method decompresses the file inside the Phar archive. Depending on how the file is compressed, the [bzip2](#ref.bzip2) or [zlib](#ref.zlib) extensions must be enabled to take advantage of this feature. As with all functionality that modifies the contents of a phar, the [phar.readonly](#ini.phar.readonly) INI variable must be off in order to succeed if the file is within a `Phar` archive. Files within `PharData` archives do not have this restriction.

# Parameters

# Return Values

# Errors/Exceptions

Throws `BadMethodCallException` if the [phar.readonly](#ini.phar.readonly) INI variable is on, or if the [bzip2](#ref.bzip2)/[zlib](#ref.zlib) extension is not available.

# Examples

<div class="example">

<div class="title">

A `PharFileInfo::decompress` example

</div>

```
<?php
try {
    $p = new Phar('/path/to/my.phar', 0, 'my.phar');
    $p['myfile.txt'] = 'hi';
    $file = $p['myfile.txt'];
    $file->compress(Phar::GZ);
    var_dump($file->isCompressed());
    $p['myfile.txt']->decompress();
    var_dump($file->isCompressed());
} catch (Exception $e) {
    echo 'Create/modify failed for my.phar: ', $e;
}
?>

    
```

    int(4096)
    bool(false)

        

</div>

# See Also

`PharFileInfo::getCompressedSize`, `PharFileInfo::isCompressed`, `PharFileInfo::compress`, `Phar::canCompress`, `Phar::isCompressed`, `Phar::compressFiles`, `Phar::decompressFiles`, `Phar::compress`, `Phar::decompress`, `Phar::getSupportedCompression`
