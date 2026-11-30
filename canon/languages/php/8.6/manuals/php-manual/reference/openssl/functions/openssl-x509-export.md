<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-x509-export.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_x509_export

Exports a certificate as a string

# Description

    bool openssl_x509_export(OpenSSLCertificate $certificate, string $output, [bool $no_text = true])

`openssl_x509_export` stores `certificate` into a string named by `output` in a PEM encoded format.

# Parameters

`output`  
On success, this will hold the PEM.

`no_text`  

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `certificate` accepts an `OpenSSLCertificate` instance now; previously, a `resource` of type `OpenSSL X.509` was accepted. |
