<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-x509-read.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_x509_read

Parse an X.509 certificate and return an object for it

# Description

    OpenSSLCertificate openssl_x509_read(OpenSSLCertificate $certificate)

`openssl_x509_read` parses the certificate supplied by `certificate` and returns an `OpenSSLCertificate` object for it.

# Parameters

`certificate`  
X509 certificate. See [Key/Certificate parameters](#openssl.certparams) for a list of valid values.

# Return Values

Returns an `OpenSSLCertificate` on success.

# Errors/Exceptions

An `E_WARNING` is emitted if the X.509 certificate cannot be retrieved.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | On success, this function returns an `OpenSSLCertificate` instance now; previously, a `resource` of type `OpenSSL X.509` was returned. |
| 8.0.0 | `certificate` accepts an `OpenSSLCertificate` instance now; previously, a `resource` of type `OpenSSL X.509` was accepted. |
