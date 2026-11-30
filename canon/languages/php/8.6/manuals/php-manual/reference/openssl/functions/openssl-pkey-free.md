<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-pkey-free.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_pkey_free

Frees a private key

# Description

    void openssl_pkey_free(OpenSSLAsymmetricKey $key)

This function frees a private key created by `openssl_pkey_new`.

# Parameters

`key`  
Resource holding the key.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | This function is now deprecated as it doesn't have an effect anymore. |
| 8.0.0 | `key` accepts an `OpenSSLAsymmetricKey` now; previously, a `resource` of type `OpenSSL key` was accepted. |
