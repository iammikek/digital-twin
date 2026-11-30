<!-- Source: PHP Documentation, php/doc-en, reference/rnp/functions/rnp-list-keys.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rnp_list_keys

Enumerate all keys present in a keyring by specified identifer type

# Description

    array rnp_list_keys(RnpFFI $ffi, string $identifier_type)

# Parameters

`ffi`  

`identifier_type`  
Key identifier type ("userid", "keyid", "grip", "fingerprint").

# Return Values

An associative array where key is an identifier string and value is a PGP key fingerprint.
