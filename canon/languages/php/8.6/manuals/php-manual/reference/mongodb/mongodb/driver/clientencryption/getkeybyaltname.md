<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/clientencryption/getkeybyaltname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\ClientEncryption::getKeyByAltName

Gets a key document by an alternate name

# Description

    object MongoDB\Driver\ClientEncryption::getKeyByAltName(string $keyAltName)

Finds a single key document in the key vault collection with the given alternate name `keyAltName`.

# Parameters

`keyAltName`  
Alternate name for the key document.

# Return Values

Returns the key document, or `null` if no document matched.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\RuntimeException

on other errors.

# See Also

MongoDB\Driver\ClientEncryption::addKeyAltName

MongoDB\Driver\ClientEncryption::removeKeyAltName
