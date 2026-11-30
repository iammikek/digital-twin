<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/clientencryption/getkey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\ClientEncryption::getKey

Gets a key document

# Description

    object MongoDB\Driver\ClientEncryption::getKey(MongoDB\BSON\Binary $keyId)

Finds a single key document in the key vault collection with the given UUID `keyId`.

# Parameters

`keyId`  
A `MongoDB\BSON\Binary` instance with subtype 4 (UUID) identifying the key document.

# Return Values

Returns the key document, or `null` if no document matched.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\RuntimeException

on other errors.
