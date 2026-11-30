<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-free-key.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_free_key

Free key resource

# Description

    void openssl_free_key(OpenSSLAsymmetricKey $key)

`openssl_free_key` frees the key associated with the specified `key` from memory.

# Parameters

`key`  

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | This function is now deprecated as it doesn't have an effect anymore. |
| 8.0.0 | `key` accepts an `OpenSSLAsymmetricKey` now; previously, a `resource` of type `OpenSSL key` was accepted. |
