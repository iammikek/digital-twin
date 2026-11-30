<!-- Source: PHP Documentation, php/doc-en, reference/mcrypt/functions/mcrypt-module-get-algo-block-size.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mcrypt_module_get_algo_block_size

Returns the blocksize of the specified algorithm

# Description

    int mcrypt_module_get_algo_block_size(string $algorithm, [string $lib_dir])

Gets the blocksize of the specified algorithm.

# Parameters

`algorithm`  
The algorithm name.

`lib_dir`  
This optional parameter can contain the location where the mode module is on the system.

# Return Values

Returns the block size of the algorithm specified in bytes.
