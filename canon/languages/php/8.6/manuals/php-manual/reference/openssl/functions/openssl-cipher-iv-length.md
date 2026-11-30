<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-cipher-iv-length.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_cipher_iv_length

Gets the cipher iv length

# Description

    int openssl_cipher_iv_length(string $cipher_algo)

Gets the cipher initialization vector (iv) length.

# Parameters

`cipher_algo`  
The cipher method, see `openssl_get_cipher_methods` for a list of potential values.

# Return Values

Returns the cipher length on success, or `false` on failure.

# Errors/Exceptions

Emits an `E_WARNING` level error when the cipher algorithm is unknown.

# Examples

<div id="openssl-cipher-iv-length.example.basic" class="example">

<div class="title">

`openssl_cipher_iv_length` example

</div>

```
<?php
$method = 'AES-128-CBC';
$ivlen = openssl_cipher_iv_length($method);

echo $ivlen;
?>

   
```

    16

       

</div>
