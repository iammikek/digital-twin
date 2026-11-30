<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/isFileFormat.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::isFileFormat

Returns true if the phar archive is based on the tar/phar/zip file format depending on the parameter

# Description

    bool Phar::isFileFormat(int $format)

# Parameters

`format`  
Either `Phar::PHAR`, `Phar::TAR`, or `Phar::ZIP` to test for the format of the archive.

# Return Values

Returns `true` if the phar archive matches the file format requested by the parameter

# Errors/Exceptions

`PharException` is thrown if the parameter is an unknown file format specifier.

# See Also

`Phar::convertToExecutable`, `Phar::convertToData`
