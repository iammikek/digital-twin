<!-- Source: PHP Documentation, php/doc-en, reference/mcrypt/functions/mcrypt-module-is-block-algorithm-mode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mcrypt_module_is_block_algorithm_mode

Returns if the specified module is a block algorithm or not

# Description

    bool mcrypt_module_is_block_algorithm_mode(string $mode, [string $lib_dir])

This function returns `true` if the mode is for use with block algorithms, otherwise it returns `false`. (e.g. `false` for stream, and `true` for cbc, cfb, ofb).

# Parameters

`mode`  
The mode to check.

`lib_dir`  
The optional `lib_dir` parameter can contain the location where the algorithm module is on the system.

# Return Values

This function returns `true` if the mode is for use with block algorithms, otherwise it returns `false`. (e.g. `false` for stream, and `true` for cbc, cfb, ofb).
