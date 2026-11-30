<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/setpassword.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::setPassword

Set the password for the active archive

# Description

    bool ZipArchive::setPassword(string $password)

Sets the password for the active archive.

# Parameters

`password`  
The password to be used for the archive.

# Return Values

# Notes

> [!NOTE]
> As of PHP 7.2.0 and libzip 1.2.0 the password is used to decompress the archive, and is also the default password for ZipArchive::setEncryptionName and ZipArchive::setEncryptionIndex. Formerly, this function only set the password to be used to decompress the archive; it did not turn a non-password-protected `ZipArchive` into a password-protected `ZipArchive`.

# See Also

ZipArchive::setEncryptionIndex, ZipArchive::setEncryptionName
