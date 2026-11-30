<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/setencryptionindex.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::setEncryptionIndex

Set the encryption method of an entry defined by its index

# Description

    bool ZipArchive::setEncryptionIndex(int $index, int $method, [string $password = null])

Set the encryption method of an entry defined by its index.

# Parameters

`index`  
Index of the entry.

`method`  
The encryption method defined by one of the ZipArchive::EM\_ constants.

`password`  
Optional password, default used when missing.

# Return Values

# Changelog

| Version | Description                 |
|---------|-----------------------------|
| 8.0.0   | `password` is now nullable. |

# Notes

> [!NOTE]
> This function is only available if built against libzip ≥ 1.2.0.

# See Also

ZipArchive::setPassword, ZipArchive::setEncryptionName
