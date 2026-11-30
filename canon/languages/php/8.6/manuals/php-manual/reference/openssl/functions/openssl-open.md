<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-open.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_open

Open sealed data

# Description

    bool openssl_open(string $data, string $output, string $encrypted_key, OpenSSLAsymmetricKey $private_key, string $cipher_algo, [string $iv = null])

`openssl_open` opens (decrypts) `data` using an envelope key that is decrypted from `encrypted_key` using `private_key`. The decryption is done using `cipher_algo` and `iv`. The IV is required only if the cipher method requires it. The function fills `output` with the decrypted data. The envelope key is usually generated when the data are sealed using a public key that is associated with the private key. See `openssl_seal` for more information.

# Parameters

`data`  
The sealed data.

`output`  
If the call is successful the opened data is returned in this parameter.

`encrypted_key`  
The encrypted symmetric key that can be decrypted using `private_key`.

`private_key`  
The private key used for decrypting `encrypted_key`.

`cipher_algo`  
The cipher method used for decryption of `data`.

> [!CAUTION]
> The default value for PHP versions prior to 8.0 is (`'RC4'`) which is considered insecure. It is strongly recommended to explicitly specify a secure cipher method.

`iv`  
The initialization vector used for decryption of `data`. It is required if the cipher method requires IV. This can be found out by calling `openssl_cipher_iv_length` with `cipher_algo`.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `private_key` accepts an `OpenSSLAsymmetricKey` or `OpenSSLCertificate` instance now; previously, a `resource` of type `OpenSSL key` or `OpenSSL X.509 CSR` was accepted. |
| 8.0.0 | `cipher_algo` is no longer an optional parameter. |

# Examples

<div class="example">

<div class="title">

`openssl_open` example

</div>

```
<?php

// $sealed, $env_key and $iv are assumed to contain the sealed data, our
// envelope key and IV. All given to us by the sealer.

// Fetch private key from file located in private_key.pem
$pkey = openssl_pkey_get_private("file://private_key.pem");

// Decrypt the data and store it in $open
if (openssl_open($sealed, $open, $env_key, $pkey, 'AES256', $iv)) {
    echo "Here is the opened data: ", $open;
} else {
    echo "Failed to open data";
}

?>

    
```

</div>

# See Also

`openssl_seal`
