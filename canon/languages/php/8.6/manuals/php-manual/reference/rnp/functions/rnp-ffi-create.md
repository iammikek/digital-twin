<!-- Source: PHP Documentation, php/doc-en, reference/rnp/functions/rnp-ffi-create.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rnp_ffi_create

Create the top-level object used for interacting with the library

# Description

    RnpFFI rnp_ffi_create(string $pub_format, string $sec_format)

# Parameters

`pub_format`  
the format of the public keyring, RNP_KEYSTORE_GPG or other RNP_KEYSTORE\_\* constant.

`sec_format`  
the format of the secret keyring, RNP_KEYSTORE_GPG or other RNP_KEYSTORE\_\* constant

# Return Values

Returns `RnpFFI` object on success.
