<!-- Source: PHP Documentation, php/doc-en, reference/rnp/functions/rnp-save-keys-to-path.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rnp_save_keys_to_path

Save keys to specified path

# Description

    bool rnp_save_keys_to_path(RnpFFI $ffi, string $format, string $output_path, int $flags)

Saves keys present in the FFI object (loaded or generated) to the specified file or directory.

# Parameters

`ffi`  

`format`  

`output_path`  
File or directory path where keys should be saved to.

`flags`  

# Return Values

Returns `true` on success.
