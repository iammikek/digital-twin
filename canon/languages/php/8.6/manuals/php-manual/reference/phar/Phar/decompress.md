<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/decompress.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::decompress

Decompresses the entire Phar archive

# Description

    Phar Phar::decompress([string $extension = null])

For tar-based and phar-based phar archives, this method decompresses the entire archive. The decompressed archive is written as a new file in the same directory as the original archive, and is returned as a new `Phar` object. The original archive is not modified.

For Zip-based phar archives, this method fails with an exception. The [zlib](#ref.zlib) extension must be enabled to decompress an archive compressed with gzip compression, and the [bzip2](#ref.bzip2) extension must be enabled in order to decompress an archive compressed with bzip2 compression. As with all functionality that modifies the contents of a phar, the [phar.readonly](#ini.phar.readonly) INI variable must be off in order to succeed.

In addition, this method automatically changes the file extension of the new archive, `.phar` by default for phar archives, or `.phar.tar` for tar-based phar archives. For example, decompressing `/path/to/my.phar.gz` creates `/path/to/my.phar`. Alternatively, a file extension may be specified with the `extension` parameter.

# Parameters

`extension`  
For decompressing, the default file extensions are `.phar` and `.phar.tar`. Use this parameter to specify another file extension. Be aware that all executable phar archives must contain `.phar` in their filename.

The extension replaces the archive's own extension (such as `.phar.gz` or `.tar.gz`), so passing `decompressed.phar` when decompressing `/path/to/my.phar.gz` creates `/path/to/my.decompressed.phar`.

# Return Values

A `Phar` object is returned on success, and `null` on failure.

# Errors/Exceptions

Throws `BadMethodCallException` if the [phar.readonly](#ini.phar.readonly) INI variable is on, the [zlib](#ref.zlib) extension is not available, the [bzip2](#ref.bzip2) extension is not enabled, or a phar with the new filename already exists.

# Changelog

| Version | Description                  |
|---------|------------------------------|
| 8.0.0   | `extension` is now nullable. |

# Examples

<div class="example">

<div class="title">

A `Phar::decompress` example

</div>

```
<?php
$p = new Phar('/path/to/my.phar', 0, 'my.phar');
$p['myfile.txt'] = 'hi';
$p['myfile2.txt'] = 'hi';
$p2 = $p->compress(Phar::GZ); // creates /path/to/my.phar.gz
$p3 = $p2->decompress('decompressed.phar'); // creates /path/to/my.decompressed.phar
?>

    
```

</div>

# See Also

`PharFileInfo::getCompressedSize`, `PharFileInfo::isCompressed`, `PharFileInfo::compress`, `PharFileInfo::decompress`, `PharData::compress`, `Phar::canCompress`, `Phar::isCompressed`, `Phar::compress`, `Phar::getSupportedCompression`, `Phar::compressFiles`, `Phar::decompressFiles`
