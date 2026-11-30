<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/getVersion.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::getVersion

Return version info of Phar archive

# Description

    string Phar::getVersion()

Returns the API version of an opened Phar archive.

# Parameters

# Return Values

The opened archive's API version. This is not to be confused with the API version that the loaded phar extension will use to create new phars. Each Phar archive has the API version hard-coded into its manifest. See [Phar file format](#phar.fileformat) documentation for more information.

# See Also

`Phar::apiVersion`
