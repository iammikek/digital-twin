<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-x509-fingerprint.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_x509_fingerprint

Calculates the fingerprint, or digest, of a given X.509 certificate

# Description

    string openssl_x509_fingerprint(OpenSSLCertificate $certificate, [string $digest_algo = "sha1"], [bool $binary = false])

`openssl_x509_fingerprint` returns the digest of `certificate` as a string.

# Parameters

`digest_algo`  
The digest method or hash algorithm to use, e.g. "sha256", one of `openssl_get_md_methods`.

`binary`  
When set to `true`, outputs raw binary data. `false` outputs lowercase hexits.

# Return Values

Returns a string containing the calculated certificate fingerprint as lowercase hexits unless `binary` is set to `true` in which case the raw binary representation of the message digest is returned.

Returns `false` on failure.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `certificate` accepts an `OpenSSLCertificate` instance now; previously, a `resource` of type `OpenSSL X.509` was accepted. |
