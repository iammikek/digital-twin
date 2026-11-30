<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-pkey-export.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_pkey_export

Gets an exportable representation of a key into a string

# Description

    bool openssl_pkey_export(OpenSSLAsymmetricKey $key, string $output, [string $passphrase = null], [array $options = null])

`openssl_pkey_export` exports `key` as a PEM encoded string and stores it into `output` (which is passed by reference).

# Parameters

`key`  

`output`  

`passphrase`  
The key is optionally protected by `passphrase`.

`options`  
`options` can be used to fine-tune the export process by specifying and/or overriding options for the openssl configuration file. See `openssl_csr_new` for more information about `options`.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `key` accepts an `OpenSSLAsymmetricKey` or `OpenSSLCertificate` instance now; previously, a `resource` of type `OpenSSL key` or `OpenSSL X.509` was accepted. |
