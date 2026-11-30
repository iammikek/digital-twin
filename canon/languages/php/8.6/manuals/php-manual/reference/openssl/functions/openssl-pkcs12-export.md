<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-pkcs12-export.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_pkcs12_export

Exports a

PKCS

\#12 Compatible Certificate Store File to variable

# Description

    bool openssl_pkcs12_export(OpenSSLCertificate $certificate, string $output, OpenSSLAsymmetricKey $private_key, string $passphrase, [array $options = []])

`openssl_pkcs12_export` stores `certificate` into a string named by `output` in a PKCS#12 file format.

# Parameters

`output`  
On success, this will hold the PKCS#12.

`private_key`  
Private key component of PKCS#12 file. See [Public/Private Key parameters](#openssl.certparams) for a list of valid values.

`passphrase`  
Encryption password for unlocking the PKCS#12 file.

`options`  
Optional array, other keys will be ignored.

| Key | Description |
|----|----|
| `"extracerts"` | array of extra certificates or a single certificate to be included in the PKCS#12 file. |
| `"friendly_name"` | string to be used for the supplied certificate and key |

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `certificate` accepts an `OpenSSLCertificate` instance now; previously, a `resource` of type `OpenSSL X.509 CSR` was accepted. |
| 8.0.0 | `private_key` accepts an `OpenSSLAsymmetricKey` or `OpenSSLCertificate` instance now; previously, a `resource` of type `OpenSSL key` or `OpenSSL X.509` was accepted. |
