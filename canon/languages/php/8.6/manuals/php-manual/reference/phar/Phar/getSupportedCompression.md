<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/getSupportedCompression.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::getSupportedCompression

Return array of supported compression algorithms

# Description

    array Phar::getSupportedCompression()

# Parameters

No parameters.

# Return Values

Returns an array containing any of `Phar::GZ` or `Phar::BZ2`, depending on the availability of the [zlib](#book.zlib) extension or the [bz2](#book.bzip2) extension.

# See Also

`PharFileInfo::getCompressedSize`, `PharFileInfo::isCompressed`, `PharFileInfo::compress`, `PharFileInfo::decompress`, `Phar::compress`, `Phar::decompress`, `Phar::canCompress`, `Phar::isCompressed`, `Phar::compressFiles`, `Phar::decompressFiles`
