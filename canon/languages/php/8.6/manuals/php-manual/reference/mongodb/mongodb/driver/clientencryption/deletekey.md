<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/clientencryption/deletekey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\ClientEncryption::deleteKey

Deletes a key document

# Description

    object MongoDB\Driver\ClientEncryption::deleteKey(MongoDB\BSON\Binary $keyId)

Removes the key document with the given UUID `keyId` from the key vault collection.

# Parameters

`keyId`  
A `MongoDB\BSON\Binary` instance with subtype 4 (UUID) identifying the key document.

# Return Values

Returns the result of the internal `deleteOne` operation on the key vault collection.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\RuntimeException

on other errors.
