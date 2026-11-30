<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-csr-export.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_csr_export

Exports a

CSR

as a string

# Description

    bool openssl_csr_export(OpenSSLCertificateSigningRequest $csr, string $output, [bool $no_text = true])

`openssl_csr_export` takes the Certificate Signing Request represented by `csr` and stores it in PEM format in `output`, which is passed by reference.

# Parameters

`output`  
on success, this string will contain the PEM encoded CSR

`no_text`  

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `csr` accepts an `OpenSSLCertificateSigningRequest` instance now; previously, a `resource` of type `OpenSSL X.509 CSR` was accepted. |

# Examples

<div class="example">

<div class="title">

openssl_csr_export() example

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
$configargs = array(
    'digest_alg' => 'sha256WithRSAEncryption'
);
$csr = openssl_csr_new($subject, $private_key, $configargs);
openssl_csr_export($csr, $csr_string);
echo $csr_string;
?>

    
```

</div>

# See Also

`openssl_csr_export_to_file`, `openssl_csr_new`, `openssl_csr_sign`
