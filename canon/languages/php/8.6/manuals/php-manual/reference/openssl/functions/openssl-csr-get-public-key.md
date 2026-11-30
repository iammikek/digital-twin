<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-csr-get-public-key.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_csr_get_public_key

Returns the public key of a

CSR

# Description

    OpenSSLAsymmetricKey openssl_csr_get_public_key(OpenSSLCertificateSigningRequest $csr, [bool $short_names = true])

`openssl_csr_get_public_key` extracts the public key from `csr` and prepares it for use by other functions.

# Parameters

`short_names`  
> [!WARNING]
> This parameter is ignored

# Return Values

Returns an `OpenSSLAsymmetricKey` on success, or `false` on error.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | On success, this function returns an `OpenSSLAsymmetricKey` instance now; previously, a `resource` of type `OpenSSL key` was returned. |
| 8.0.0 | `csr` accepts an `OpenSSLCertificateSigningRequest` instance now; previously, a `resource` of type `OpenSSL X.509 CSR` was accepted. |

# Examples

<div class="example">

<div class="title">

openssl_csr_get_public_key() example

</div>

```
<?php
$subject = array(
    "commonName" => "example.com",
);
$private_key = openssl_pkey_new(array(
    "private_key_bits" => 2048,
    "private_key_type" => OPENSSL_KEYTYPE_RSA,
));
$csr = openssl_csr_new($subject, $private_key, array('digest_alg' => 'sha256') );
$public_key = openssl_csr_get_public_key($csr);
$info = openssl_pkey_get_details($public_key);
echo $info['key'];
?>

    
```

</div>

# See Also

`openssl_csr_get_subject`, `openssl_csr_new`, `openssl_pkey_get_details`, `openssl_pkey_export_to_file`, `openssl_pkey_export`
