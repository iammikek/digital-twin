<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/clientencryption/addkeyaltname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\ClientEncryption::addKeyAltName

Adds an alternate name to a key document

# Description

    object MongoDB\Driver\ClientEncryption::addKeyAltName(MongoDB\BSON\Binary $keyId, string $keyAltName)

Adds `keyAltName` to the set of alternate names for the key document with the given UUID `keyId`.

# Parameters

`keyId`  
A `MongoDB\BSON\Binary` instance with subtype 4 (UUID) identifying the key document.

`keyAltName`  
Alternate name to add to the key document.

# Return Values

Returns the previous version of the key document, or `null` if no document matched.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\RuntimeException

on other errors.

# See Also

MongoDB\Driver\ClientEncryption::getKeyByAltName

MongoDB\Driver\ClientEncryption::removeKeyAltName
