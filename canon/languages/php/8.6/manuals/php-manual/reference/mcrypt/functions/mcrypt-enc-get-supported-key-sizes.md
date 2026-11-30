<!-- Source: PHP Documentation, php/doc-en, reference/mcrypt/functions/mcrypt-enc-get-supported-key-sizes.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mcrypt_enc_get_supported_key_sizes

Returns an array with the supported keysizes of the opened algorithm

# Description

    array mcrypt_enc_get_supported_key_sizes(resource $td)

Gets the supported key sizes of the opened algorithm.

# Parameters

`td`  
The encryption descriptor.

# Return Values

Returns an array with the key sizes supported by the algorithm specified by the encryption descriptor. If it returns an empty array then all key sizes between 1 and `mcrypt_enc_get_key_size` are supported by the algorithm.

# Examples

<div class="example">

<div class="title">

`mcrypt_enc_get_supported_key_sizes` example

</div>

```
<?php
    $td = mcrypt_module_open('rijndael-256', '', 'ecb', '');
    var_dump(mcrypt_enc_get_supported_key_sizes($td));
?>

   
```

    array(3) {
      [0]=>
      int(16)
      [1]=>
      int(24)
      [2]=>
      int(32)
    }

       

</div>
