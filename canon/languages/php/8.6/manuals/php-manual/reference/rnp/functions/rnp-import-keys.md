<!-- Source: PHP Documentation, php/doc-en, reference/rnp/functions/rnp-import-keys.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rnp_import_keys

Import keys from PHP string to the keyring and receive JSON describing new/updated keys

# Description

    string rnp_import_keys(RnpFFI $ffi, string $input, int $flags)

# Parameters

`ffi`  

`input`  
OpenPGP packets containing key(s) to be loaded. Can be either binary or ASCII armored.

`flags`  
See `RNP_LOAD_SAVE_*` predefined constants.

# Return Values

JSON string with information about new and updated keys on success.
