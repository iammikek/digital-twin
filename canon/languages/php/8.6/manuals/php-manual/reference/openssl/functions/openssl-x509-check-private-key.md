<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-x509-check-private-key.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_x509_check_private_key

Checks if a private key corresponds to a certificate

# Description

    bool openssl_x509_check_private_key(OpenSSLCertificate $certificate, OpenSSLAsymmetricKey $private_key)

Checks whether the given `private_key` is the private key that corresponds to `certificate`.

> [!WARNING]
> The function does not check if `private_key` is indeed a private key or not. It merely compares the public materials (e.g. exponent and modulus of an RSA key) and/or key parameters (e.g. EC params of an EC key) of a key pair.
>
> This means, for example, that a public key could be given for `private_key` and the function may return `true`.

# Parameters

`certificate`  
The certificate.

`private_key`  
The private key.

# Return Values

Returns `true` if `private_key` is the private key that corresponds to `certificate`, or `false` otherwise.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `certificate` accepts an `OpenSSLCertificate` instance now; previously, a `resource` of type `OpenSSL X.509` was accepted. |
| 8.0.0 | `private_key` accepts an `OpenSSLAsymmetricKey` or `OpenSSLCertificate` instance now; previously, a `resource` of type `OpenSSL key` or `OpenSSL X.509` was accepted. |
