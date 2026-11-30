<!-- Source: PHP Documentation, php/doc-en, reference/rnp/functions/rnp-save-keys.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rnp_save_keys

Save keys to PHP string

# Description

    bool rnp_save_keys(RnpFFI $ffi, string $format, string $output, int $flags)

Note that for G10, the output must be a directory (which must already exist).

# Parameters

`ffi`  

`format`  

`output`  
key packets will be saved to the string referenced by `output`.

`flags`  

# Return Values

Returns `true` on success.
