<!-- Source: PHP Documentation, php/doc-en, reference/rnp/functions/rnp-key-export.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rnp_key_export

Export a key

# Description

    string rnp_key_export(RnpFFI $ffi, string $key_fp, int $flags)

# Parameters

`ffi`  

`key_fp`  
Key fingerprint.

`flags`  
See `RNP_KEY_EXPORT_*` predefined constants (except `RNP_KEY_EXPORT_BASE64`).

# Return Values

OpenPGP packets of exported key (binary or ASCII-armored) on success.
