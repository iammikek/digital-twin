<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/getSupportedSignatures.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::getSupportedSignatures

Return array of supported signature types

# Description

    array Phar::getSupportedSignatures()

Return array of supported signature types

# Parameters

No parameters.

# Return Values

Returns an array containing any of `MD5`, `SHA-1`, `SHA-256`, `SHA-512`, or `OpenSSL`.

# See Also

`Phar::getSignature`, `Phar::setSignatureAlgorithm`
