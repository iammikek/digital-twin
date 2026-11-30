<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-sign.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_sign

Generate signature

# Description

    bool openssl_sign(string $data, string $signature, OpenSSLAsymmetricKey $private_key, [string $algorithm = OPENSSL_ALGO_SHA1], [int $padding = 0])

`openssl_sign` computes a signature for the specified `data` by generating a cryptographic digital signature using the private key associated with `private_key`. Note that the data itself is not encrypted.

# Parameters

`data`  
The string of data you wish to sign

`signature`  
If the call was successful the signature is returned in `signature`.

`private_key`  
`OpenSSLAsymmetricKey` - a key, returned by `openssl_get_privatekey`

`string` - a PEM formatted key

`algorithm`  
`int` - one of these [Digest Algorithms](#openssl.signature-algos), or `0` for signature algorithms that do not accept a digest algorithm as a parameter. This value of `0` is only available when PHP is compiled with OpenSSL 3.0+.

`string` - a valid string returned by `openssl_get_md_methods` example, "sha256WithRSAEncryption" or "sha384".

`padding`  
RSA-PSS padding to use. It can be either `OPENSSL_PKCS1_PADDING`, `OPENSSL_PKCS1_PSS_PADDING`, or `0`.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | The optional parameter `padding` has been added. |
| 8.0.0 | `private_key` accepts an `OpenSSLAsymmetricKey` or `OpenSSLCertificate` instance now; previously, a `resource` of type `OpenSSL key` or `OpenSSL X.509` was accepted. |

# Examples

<div class="example">

<div class="title">

`openssl_sign` example

</div>

```
<?php
// $data is assumed to contain the data to be signed

// fetch private key from file and ready it
$pkeyid = openssl_pkey_get_private("file://src/openssl-0.9.6/demos/sign/key.pem");

// compute signature
openssl_sign($data, $signature, $pkeyid);

// free the key from memory
openssl_free_key($pkeyid);
?>

    
```

</div>

<div class="example">

<div class="title">

`openssl_sign` example

</div>

```
<?php
//data you want to sign
$data = 'my data';

//create new private and public key
$new_key_pair = openssl_pkey_new(array(
    "private_key_bits" => 2048,
    "private_key_type" => OPENSSL_KEYTYPE_RSA,
));
openssl_pkey_export($new_key_pair, $private_key_pem);

$details = openssl_pkey_get_details($new_key_pair);
$public_key_pem = $details['key'];

//create signature
openssl_sign($data, $signature, $private_key_pem, OPENSSL_ALGO_SHA256);

//save for later
file_put_contents('private_key.pem', $private_key_pem);
file_put_contents('public_key.pem', $public_key_pem);
file_put_contents('signature.dat', $signature);

//verify signature
$r = openssl_verify($data, $signature, $public_key_pem, "sha256WithRSAEncryption");
var_dump($r);
?>

    
```

</div>

# See Also

`openssl_verify`
