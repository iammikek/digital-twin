<!-- Source: PHP Documentation, php/doc-en, reference/openssl/cert-verification.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Certificate Verification

When calling a function that will verify a signature/certificate, the `ca_info` parameter is an array containing file and directory names that specify the locations of trusted CA files. If a directory is specified, then it must be a correctly formed hashed directory as the `openssl` command would use.
