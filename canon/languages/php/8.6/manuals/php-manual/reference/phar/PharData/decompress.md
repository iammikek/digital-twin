<!-- Source: PHP Documentation, php/doc-en, reference/phar/PharData/decompress.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PharData::decompress

Decompresses the entire Phar archive

# Description

    PharData PharData::decompress([string $extension = null])

For tar-based archives, this method decompresses the entire archive.

For Zip-based archives, this method fails with an exception. The [zlib](#ref.zlib) extension must be enabled to decompress an archive compressed with gzip compression, and the [bzip2](#ref.bzip2) extension must be enabled in order to decompress an archive compressed with bzip2 compression.

In addition, this method automatically renames the file extension of the archive, `.tar` by default. Alternatively, a file extension may be specified with the `extension` parameter.

# Parameters

`extension`  
For decompressing, the default file extension is `.tar`. Use this parameter to specify another file extension. Be aware that only executable archives can contain `.phar` in their filename.

# Return Values

A `PharData` object is returned on success, or `null` on failure.

# Errors/Exceptions

Throws `BadMethodCallException` if the [zlib](#ref.zlib) extension is not available, or the [bzip2](#ref.bzip2) extension is not enabled.

# Changelog

| Version | Description                  |
|---------|------------------------------|
| 8.0.0   | `extension` is now nullable. |

# Examples

<div class="example">

<div class="title">

A `PharData::decompress` example

</div>

```
<?php
$p = new PharData('/path/to/my.tar.gz');
$p->decompress(); // creates /path/to/my.tar
?>

    
```

</div>

# See Also

`PharFileInfo::getCompressedSize`, `PharFileInfo::isCompressed`, `PharFileInfo::compress`, `PharFileInfo::decompress`, `PharData::compress`, `Phar::canCompress`, `Phar::isCompressed`, `PharData::compress`, `Phar::getSupportedCompression`, `PharData::compressFiles`, `PharData::decompressFiles`
