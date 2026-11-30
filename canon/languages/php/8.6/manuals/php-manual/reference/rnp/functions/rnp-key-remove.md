<!-- Source: PHP Documentation, php/doc-en, reference/rnp/functions/rnp-key-remove.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rnp_key_remove

Remove a key from keyring(s)

# Description

    bool rnp_key_remove(RnpFFI $ffi, string $key_fp, int $flags)

Note: you need to call `rnp_save_keys` to write updated keyring(s) out.

# Parameters

`ffi`  

`key_fp`  
Key fingerprint.

`flags`  
See `RNP_KEY_REMOVE_*` constants. Flag `RNP_KEY_REMOVE_SUBKEYS` will work only for the primary key and will remove all of its subkeys as well.

# Return Values

Returns `true` on success.
