<!-- Source: PHP Documentation, php/doc-en, reference/rnp/functions/rnp-load-keys-from-path.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rnp_load_keys_from_path

Load keys from specified path

# Description

    bool rnp_load_keys_from_path(RnpFFI $ffi, string $format, string $input_path, int $flags)

Note that for G10, the input must be a directory (which must already exist).

# Parameters

`ffi`  

`format`  

`input_path`  
file or directory containing the keys.

`flags`  

# Return Values

Returns `true` on success.
