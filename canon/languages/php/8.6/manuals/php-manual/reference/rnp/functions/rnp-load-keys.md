<!-- Source: PHP Documentation, php/doc-en, reference/rnp/functions/rnp-load-keys.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rnp_load_keys

Load keys from PHP string

# Description

    bool rnp_load_keys(RnpFFI $ffi, string $format, string $input, int $flags)

Note that for G10, the input must be a directory (which must already exist).

# Parameters

`ffi`  

`format`  

`input`  
OpenPGP packets containing key(s) to be loaded. Can be either binary or ASCII armored.

`flags`  

# Return Values

Returns `true` on success.
