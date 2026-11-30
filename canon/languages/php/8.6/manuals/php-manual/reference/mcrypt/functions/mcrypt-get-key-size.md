<!-- Source: PHP Documentation, php/doc-en, reference/mcrypt/functions/mcrypt-get-key-size.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mcrypt_get_key_size

Gets the key size of the specified cipher

# Description

    int mcrypt_get_key_size(int $cipher)

    int mcrypt_get_key_size(string $cipher, string $mode)

The first prototype is when linked against libmcrypt 2.2.x, the second when linked against libmcrypt 2.4.x or 2.5.x.

`mcrypt_get_key_size` is used to get the size of a key of the specified `cipher` (in combination with an encryption mode).

It is more useful to use the `mcrypt_enc_get_key_size` function as this uses the resource returned by `mcrypt_module_open`.

# Parameters

`cipher`  

`mode`  

# Return Values

Returns the maximum supported key size of the algorithm in bytes .

# Examples

<div class="example">

<div class="title">

`mcrypt_get_key_size` Example

</div>

```
<?php
    echo mcrypt_get_key_size('tripledes', 'ecb');
?>

   
```

The example above shows how to use this function when linked against libmcrypt 2.4.x or 2.5.x.

    24

       

</div>

# See Also

mcrypt_get_block_size

mcrypt_enc_get_key_size

mcrypt_encrypt
