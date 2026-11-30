<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-pkey-export-to-file.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_pkey_export_to_file

Gets an exportable representation of a key into a file

# Description

    bool openssl_pkey_export_to_file(OpenSSLAsymmetricKey $key, string $output_filename, [string $passphrase = null], [array $options = null])

`openssl_pkey_export_to_file` saves an ascii-armoured (PEM encoded) rendition of `key` into the file named by `output_filename`.

# Parameters

`key`  

`output_filename`  
Path to the output file.

`passphrase`  
The key can be optionally protected by a `passphrase`.

`options`  
`options` can be used to fine-tune the export process by specifying and/or overriding options for the openssl configuration file. See `openssl_csr_new` for more information about `options`.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `key` accepts an `OpenSSLAsymmetricKey` or `OpenSSLCertificate` instance now; previously, a `resource` of type `OpenSSL key` or `OpenSSL X.509` was accepted. |
