<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/iscompressionmethoddupported.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::isCompressionMethodSupported

Check if a compression method is supported by libzip

# Description

    bool ZipArchive::isCompressionMethodSupported(int $method, [bool $enc = true])

Check if a compression method is supported by libzip.

# Parameters

`method`  
The compression method, one of the `ZipArchive::CM_*` constants.

`enc`  
If `true` check for compression, else check for decompression.

# Return Values

# Notes

> [!NOTE]
> This function is only available if built against libzip ≥ 1.7.0.

# See Also

ZipArchive::setCompressionIndex, ZipArchive::setCompressionName
