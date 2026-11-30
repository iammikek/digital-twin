<!-- Source: PHP Documentation, php/doc-en, reference/mcrypt/functions/mcrypt-module-is-block-algorithm.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mcrypt_module_is_block_algorithm

This function checks whether the specified algorithm is a block algorithm

# Description

    bool mcrypt_module_is_block_algorithm(string $algorithm, [string $lib_dir])

This function returns `true` if the specified algorithm is a block algorithm, or `false` if it is a stream one.

# Parameters

`algorithm`  
The algorithm to check.

`lib_dir`  
The optional `lib_dir` parameter can contain the location where the algorithm module is on the system.

# Return Values

This function returns `true` if the specified algorithm is a block algorithm, or `false` if it is a stream one.
