<!-- Source: PHP Documentation, php/doc-en, reference/hash/functions/hash-final.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

hash_final

Finalize an incremental hash and return resulting digest

# Description

    string hash_final(HashContext $context, [bool $binary = false])

# Parameters

`context`  
Hashing context returned by `hash_init`.

`binary`  
When set to `true`, outputs raw binary data. `false` outputs lowercase hexits.

# Return Values

Returns a string containing the calculated message digest as lowercase hexits unless `binary` is set to true in which case the raw binary representation of the message digest is returned.

# Changelog

| Version | Description                               |
|---------|-------------------------------------------|
| 7.2.0   | Accept `HashContext` instead of resource. |

# See Also

`hash_init`, `hash_update`, `hash_update_stream`, `hash_update_file`
