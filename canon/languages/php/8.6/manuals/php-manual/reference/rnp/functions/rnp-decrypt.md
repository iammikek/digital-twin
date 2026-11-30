<!-- Source: PHP Documentation, php/doc-en, reference/rnp/functions/rnp-decrypt.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rnp_decrypt

Decrypt PGP message

# Description

    string rnp_decrypt(RnpFFI $ffi, string $input)

Private keys used for decryption should be loaded into the FFI object before calling this function. If password encryption was used, then password provider should be set by calling `rnp_ffi_set_pass_provider`.

# Parameters

`ffi`  

`input`  
Encrypted message.

# Return Values

Decrypted message on success.
