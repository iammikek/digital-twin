<!-- Source: PHP Documentation, php/doc-en, reference/rnp/functions/rnp-locate-key.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rnp_locate_key

Search for the key

# Description

    string rnp_locate_key(RnpFFI $ffi, string $identifier_type, string $identifier)

Note: only valid userids are checked while searching by userid.

# Parameters

`ffi`  

`identifier_type`  
Identifier type string: "userid", "keyid", "fingerprint", "grip".

`identifier`  
PGP User ID (name and email) for "userid" type, hexadecimal string that represents key id, fingerprint or key grip correspondingly.

# Return Values

Returns hexadecimal fingerprint of the key found on success.
