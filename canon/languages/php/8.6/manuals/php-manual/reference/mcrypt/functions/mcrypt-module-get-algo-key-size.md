<!-- Source: PHP Documentation, php/doc-en, reference/mcrypt/functions/mcrypt-module-get-algo-key-size.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mcrypt_module_get_algo_key_size

Returns the maximum supported keysize of the opened mode

# Description

    int mcrypt_module_get_algo_key_size(string $algorithm, [string $lib_dir])

Gets the maximum supported keysize of the opened mode.

# Parameters

`algorithm`  
The algorithm name.

`lib_dir`  
This optional parameter can contain the location where the mode module is on the system.

# Return Values

This function returns the maximum supported key size of the algorithm specified in bytes.
