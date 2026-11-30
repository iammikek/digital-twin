<!-- Source: PHP Documentation, php/doc-en, reference/mcrypt/functions/mcrypt-decrypt.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mcrypt_decrypt

Decrypts crypttext with given parameters

# Description

    string mcrypt_decrypt(string $cipher, string $key, string $data, string $mode, [string $iv])

Decrypts the `data` and returns the unencrypted data.

# Parameters

`cipher`  

`key`  
The key with which the data was encrypted. If the provided key size is not supported by the cipher, the function will emit a warning and return `false`

`data`  
The data that will be decrypted with the given `cipher` and `mode`. If the size of the data is not n \* blocksize, the data will be padded with '`\0`'.

`mode`  

`iv`  

# Return Values

Returns the decrypted data as a string .

# See Also

mcrypt_encrypt
