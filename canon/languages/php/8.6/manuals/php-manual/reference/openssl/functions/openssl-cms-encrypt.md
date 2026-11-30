<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-cms-encrypt.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_cms_encrypt

Encrypt a CMS message

# Description

    bool openssl_cms_encrypt(string $input_filename, string $output_filename, OpenSSLCertificate $certificate, array $headers, [int $flags = 0], [int $encoding = OPENSSL_ENCODING_SMIME], [string $cipher_algo = OPENSSL_CIPHER_AES_128_CBC])

This function encrypts content to one or more recipients, based on the certificates that are passed to it.

# Parameters

`input_filename`  
The file to be encrypted.

`output_filename`  
The output file.

`certificate`  
Recipients to encrypt to.

`headers`  
Headers to include when S/MIME is used.

`flags`  
Flags to be passed to CMS_sign.

`encoding`  
An encoding to output. One of `OPENSSL_ENCODING_SMIME`, `OPENSSL_ENCODING_DER` or `OPENSSL_ENCODING_PEM`.

`cipher_algo`  
One of the [cipher constants](#openssl.ciphers) or, as of PHP 8.5.0, the name of a cipher method as returned by `openssl_get_cipher_methods`. Using a name allows ciphers that have no cipher constant, such as the AES GCM ciphers (for example `"AES-128-GCM"`), which produce auth enveloped data.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | `cipher_algo` is now of type `int` or `string`. Previously, it was of type `int`. |
| 8.1.0 | The default cipher algorithm (`cipher_algo`) is now AES-128-CBC (`OPENSSL_CIPHER_AES_128_CBC`). Previously, PKCS7/CMS was used (`OPENSSL_CIPHER_RC2_40`). |
