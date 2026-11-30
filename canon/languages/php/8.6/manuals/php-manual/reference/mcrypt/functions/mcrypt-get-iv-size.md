<!-- Source: PHP Documentation, php/doc-en, reference/mcrypt/functions/mcrypt-get-iv-size.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mcrypt_get_iv_size

Returns the size of the IV belonging to a specific cipher/mode combination

# Description

    int mcrypt_get_iv_size(string $cipher, string $mode)

Gets the size of the IV belonging to a specific `cipher`/`mode` combination.

It is more useful to use the `mcrypt_enc_get_iv_size` function as this uses the resource returned by `mcrypt_module_open`.

# Parameters

`cipher`  

`mode`  
The IV is ignored in ECB mode as this mode does not require it. You will need to have the same IV (think: starting point) both at encryption and decryption stages, otherwise your encryption will fail.

# Return Values

Returns the size of the Initialization Vector (IV) in bytes. On error the function returns `false`. If the IV is ignored in the specified cipher/mode combination zero is returned.

# Examples

<div class="example">

<div class="title">

`mcrypt_get_iv_size` Example

</div>

```
<?php
    echo mcrypt_get_iv_size(MCRYPT_CAST_256, MCRYPT_MODE_CFB) . "\n";

    echo mcrypt_get_iv_size('des', 'ecb') . "\n";
?>

   
```

</div>

# See Also

mcrypt_get_block_size

mcrypt_enc_get_iv_size

mcrypt_create_iv
