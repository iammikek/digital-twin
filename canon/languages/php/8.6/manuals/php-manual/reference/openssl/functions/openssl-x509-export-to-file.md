<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-x509-export-to-file.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_x509_export_to_file

Exports a certificate to file

# Description

    bool openssl_x509_export_to_file(OpenSSLCertificate $certificate, string $output_filename, [bool $no_text = true])

`openssl_x509_export_to_file` stores `certificate` into a file named by `output_filename` in a PEM encoded format.

# Parameters

`output_filename`  
Path to the output file.

`no_text`  

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `certificate` accepts an `OpenSSLCertificate` instance now; previously, a `resource` of type `OpenSSL X.509` was accepted. |
