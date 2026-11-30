<!-- Source: PHP Documentation, php/doc-en, reference/phar/PharFileInfo/compress.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PharFileInfo::compress

Compresses the current Phar entry with either zlib or bzip2 compression

# Description

    true PharFileInfo::compress(int $compression)

This method compresses the file inside the Phar archive using either bzip2 compression or zlib compression. The [bzip2](#ref.bzip2) or [zlib](#ref.zlib) extension must be enabled to take advantage of this feature. In addition, if the file is already compressed, the respective extension must be enabled in order to decompress the file. As with all functionality that modifies the contents of a phar, the [phar.readonly](#ini.phar.readonly) INI variable must be off in order to succeed if the file is within a `Phar` archive. Files within `PharData` archives do not have this restriction.

# Parameters

`compression`  
Compression must be `Phar::GZ` or `Phar::BZ2`.

# Return Values

# Errors/Exceptions

Throws `BadMethodCallException` if the [phar.readonly](#ini.phar.readonly) INI variable is on, or if the [bzip2](#ref.bzip2)/[zlib](#ref.zlib) extension is not available.

# Examples

<div class="example">

<div class="title">

A `PharFileInfo::compress` example

</div>

```
<?php
try {
    $p = new Phar('/path/to/my.phar', 0, 'my.phar');
    $p['myfile.txt'] = 'hi';
    $file = $p['myfile.txt'];
    var_dump($file->isCompressed(Phar::BZ2));
    $p['myfile.txt']->compress(Phar::BZ2);
    var_dump($file->isCompressed(Phar::BZ2));
} catch (Exception $e) {
    echo 'Create/modify operations on my.phar failed: ', $e;
}
?>

    
```

    bool(false)
    bool(true)

        

</div>

# See Also

`PharFileInfo::getCompressedSize`, `PharFileInfo::isCompressed`, `PharFileInfo::decompress`, `Phar::canCompress`, `Phar::isCompressed`, `Phar::compressFiles`, `Phar::decompressFiles`, `Phar::compress`, `Phar::decompress`, `Phar::getSupportedCompression`
