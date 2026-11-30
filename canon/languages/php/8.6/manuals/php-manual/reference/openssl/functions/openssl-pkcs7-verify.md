<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-pkcs7-verify.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_pkcs7_verify

Verifies the signature of an S/MIME signed message

# Description

    bool openssl_pkcs7_verify(string $input_filename, int $flags, [string $signers_certificates_filename = null], [array $ca_info = []], [string $untrusted_certificates_filename = null], [string $content = null], [string $output_filename = null])

`openssl_pkcs7_verify` reads the S/MIME message contained in the given file and examines the digital signature.

# Parameters

`input_filename`  
Path to the message.

`flags`  
`flags` can be used to affect how the signature is verified - see [PKCS7 constants](#openssl.pkcs7.flags) for more information.

`signers_certificates_filename`  
If the `signers_certificates_filename` is specified, it should be a string holding the name of a file into which the certificates of the persons that signed the messages will be stored in PEM format.

`ca_info`  
If the `ca_info` is specified, it should hold information about the trusted CA certificates to use in the verification process - see [certificate verification](#openssl.cert.verification) for more information about this parameter.

`untrusted_certificates_filename`  
If the `untrusted_certificates_filename` is specified, it is the filename of a file containing a bunch of certificates to use as untrusted CAs.

`content`  
You can specify a filename with `content` that will be filled with the verified data, but with the signature information stripped.

`output_filename`  

# Return Values

Returns `true` if the signature is verified, `false` if it is not correct (the message has been tampered with, or the signing certificate is invalid), or -1 on error.

> [!WARNING]
> Both `true` and `-1` are [truthy](#language.types.boolean.casting), so a plain truth test such as `if (openssl_pkcs7_verify(...))` treats an error as a successful verification. The result must be compared strictly against `true`.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `signers_certificates_filename`, `untrusted_certificates_filename`, `content` and `output_filename` are nullable now. |
| 7.2.0 | The `output_filename` parameter was added. |

# Notes

> [!NOTE]
> As specified in RFC 2045, lines may not be longer than 76 characters in the `input_filename` parameter.
