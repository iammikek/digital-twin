<!-- Source: PHP Documentation, php/doc-en, reference/password/functions/password-get-info.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

password_get_info

Returns information about the given hash

# Description

    array password_get_info(string $hash)

When passed in a valid hash created by an algorithm supported by `password_hash`, this function will return an array of information about that hash.

# Parameters

`hash`  

# Return Values

Returns an associative array with three elements:

- `algo`, which will match a [password algorithm constant](#password.constants)

- `algoName`, which has the human readable name of the algorithm

- `options`, which includes the options provided when calling `password_hash`
