<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-csr-export-to-file.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_csr_export_to_file

Exports a

CSR

to a file

# Description

    bool openssl_csr_export_to_file(OpenSSLCertificateSigningRequest $csr, string $output_filename, [bool $no_text = true])

`openssl_csr_export_to_file` takes the Certificate Signing Request represented by `csr` and saves it in PEM format into the file named by `output_filename`.

# Parameters

`output_filename`  
Path to the output file.

`no_text`  

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `csr` accepts an `OpenSSLCertificateSigningRequest` instance now; previously, a `resource` of type `OpenSSL X.509 CSR` was accepted. |

# Examples

<div class="example">

<div class="title">

openssl_csr_export_to_file() example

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
$csr = openssl_csr_new($subject, $private_key, array('digest_alg' => 'sha384') );
openssl_pkey_export_to_file($private_key, 'example-priv.key');
// Along with the subject, the CSR contains the public key corresponding to the private key
openssl_csr_export_to_file($csr, 'example-csr.pem');
?>

    
```

</div>

# See Also

`openssl_csr_export`, `openssl_csr_new`, `openssl_csr_sign`
