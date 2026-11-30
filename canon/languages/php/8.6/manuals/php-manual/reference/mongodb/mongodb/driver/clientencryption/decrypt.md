<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/clientencryption/decrypt.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\ClientEncryption::decrypt

Decrypt a value

# Description

    mixed MongoDB\Driver\ClientEncryption::decrypt(MongoDB\BSON\Binary $value)

Decrypts the value.

# Parameters

`value`  
A `MongoDB\BSON\Binary` instance with subtype 6 containing the encrypted value.

# Return Values

Returns the decrypted value as it was passed to `MongoDB\Driver\ClientEncryption::encrypt`.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\EncryptionException

if an error occurs while decrypting the value

# See Also

MongoDB\Driver\ClientEncryption::encrypt
