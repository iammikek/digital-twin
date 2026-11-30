<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/clientencryption/encrypt.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\ClientEncryption::encrypt

Encrypt a value

# Description

    MongoDB\BSON\Binary MongoDB\Driver\ClientEncryption::encrypt(mixed $value, [array $options = null])

Encrypts the value.

# Parameters

`value`  
The value to be encrypted. Any value that can be inserted into MongoDB can be encrypted using this method.

# Return Values

Returns the encrypted value as `MongoDB\BSON\Binary` object with subtype 6.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\EncryptionException

if an error occurs while encrypting the value

# Changelog

| Version | Description |
|----|----|
| PECL mongodb 1.20.0 | Added the `"trimFactor"` range option. The `"sparsity"` range option is now optional. |
| PECL mongodb 1.16.0 | Added the `"rangeOpts"` option. |
| PECL mongodb 1.14.0 | Added the `"contentionFactor"` and `"queryType"` options. |

# See Also

MongoDB\Driver\ClientEncryption::decrypt

MongoDB\Driver\ClientEncryption::encryptExpression
