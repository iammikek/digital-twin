<!-- Source: PHP Documentation, php/doc-en, reference/rnp/functions/rnp-import-signatures.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rnp_import_signatures

Import standalone signatures to the keyring and receive JSON describing updated keys

# Description

    string rnp_import_signatures(RnpFFI $ffi, string $input, int $flags)

# Parameters

`ffi`  

`input`  
OpenPGP packets containing signatures to be imported. Can be either binary or ASCII armored.

`flags`  
Currently must be 0.

# Return Values

JSON string with information about updated keys on success.
