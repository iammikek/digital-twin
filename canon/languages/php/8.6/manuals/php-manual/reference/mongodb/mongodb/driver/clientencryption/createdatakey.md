<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/clientencryption/createdatakey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\ClientEncryption::createDataKey

Creates a key document

# Description

    MongoDB\BSON\Binary MongoDB\Driver\ClientEncryption::createDataKey(string $kmsProvider, [array $options = null])

Creates a new key document and inserts it into the key vault collection.

# Parameters

`kmsProvider`  
The KMS provider (e.g. `"local"`, `"aws"`) that will be used to encrypt the new data key.

`options`  
| Option | Type | Description |
|----|----|----|
| masterKey | `array` | The masterKey document identifies a KMS-specific key used to encrypt the new data key. This option is required unless `kmsProvider` is `"local"`. |
| keyAltNames | `array` | An optional list of string alternate names used to reference a key. If a key is created with alternate names, then encryption may refer to the key by the unique alternate name instead of by `_id`. |
| keyMaterial | `MongoDB\BSON\Binary` | An optional 96-byte value to use as custom key material for the data key being created. If keyMaterial is given, the custom key material is used for encrypting and decrypting data. Otherwise, the key material for the new data key is generated from a cryptographically secure random device. |

Data key options

# Return Values

Returns the identifier of the new key as a `MongoDB\BSON\Binary` object with subtype 4 (UUID).

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\RuntimeException

on other errors.

# Changelog

| Version | Description |
|----|----|
| PECL mongodb 1.20.0 | Added `"delegated"` to the KMIP provider masterKey options. |
| PECL mongodb 1.15.0 | Added the `"keyMaterial"` option. |
| PECL mongodb 1.10.0 | Azure and GCP are now supported as KMS providers for client-side encryption. |
