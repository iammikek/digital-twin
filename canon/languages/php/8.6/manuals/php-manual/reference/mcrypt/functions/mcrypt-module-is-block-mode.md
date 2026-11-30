<!-- Source: PHP Documentation, php/doc-en, reference/mcrypt/functions/mcrypt-module-is-block-mode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mcrypt_module_is_block_mode

Returns if the specified mode outputs blocks or not

# Description

    bool mcrypt_module_is_block_mode(string $mode, [string $lib_dir])

This function returns `true` if the mode outputs blocks of bytes or `false` if it outputs just bytes. (e.g. `true` for cbc and ecb, and `false` for cfb and stream).

# Parameters

`mode`  

`lib_dir`  
The optional `lib_dir` parameter can contain the location where the algorithm module is on the system.

# Return Values

This function returns `true` if the mode outputs blocks of bytes or `false` if it outputs just bytes. (e.g. `true` for cbc and ecb, and `false` for cfb and stream).
