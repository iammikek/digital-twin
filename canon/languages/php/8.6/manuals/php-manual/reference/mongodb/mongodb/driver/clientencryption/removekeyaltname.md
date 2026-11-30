<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/clientencryption/removekeyaltname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\ClientEncryption::removeKeyAltName

Removes an alternate name from a key document

# Description

    object MongoDB\Driver\ClientEncryption::removeKeyAltName(MongoDB\BSON\Binary $keyId, string $keyAltName)

Removes `keyAltName` from the set of alternate names for the key document with the given UUID `keyId`.

# Parameters

`keyId`  
A `MongoDB\BSON\Binary` instance with subtype 4 (UUID) identifying the key document.

`keyAltName`  
Alternate name to remove from the key document.

# Return Values

Returns the previous version of the key document, or `null` if no document matched.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\RuntimeException

on other errors.

# See Also

MongoDB\Driver\ClientEncryption::addKeyAltName

MongoDB\Driver\ClientEncryption::getKeyByAltName
