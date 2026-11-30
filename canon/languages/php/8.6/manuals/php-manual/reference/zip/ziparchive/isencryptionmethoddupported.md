<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/isencryptionmethoddupported.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::isEncryptionMethodSupported

Check if a encryption method is supported by libzip

# Description

    bool ZipArchive::isEncryptionMethodSupported(int $method, [bool $enc = true])

Check if a compression method is supported by libzip.

# Parameters

`method`  
The encryption method, one of the `ZipArchive::EM_*` constants.

`enc`  
If `true` check for encryption, else check for decryption.

# Return Values

# Notes

> [!NOTE]
> This function is only available if built against libzip ≥ 1.7.0.

# See Also

ZipArchive::setEncryptionIndex, ZipArchive::setEncryptionName
