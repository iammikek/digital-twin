<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-x509-free.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_x509_free

Free certificate resource

# Description

    void openssl_x509_free(OpenSSLCertificate $certificate)

`openssl_x509_free` frees the certificate associated with the specified `certificate` resource from memory.

# Parameters

`certificate`  

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | This function is now deprecated as it doesn't have an effect anymore. |
| 8.0.0 | `certificate` accepts an `OpenSSLCertificate` instance now; previously, a `resource` of type `OpenSSL X.509` was accepted. |
