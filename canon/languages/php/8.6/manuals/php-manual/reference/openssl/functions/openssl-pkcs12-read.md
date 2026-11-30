<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-pkcs12-read.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_pkcs12_read

Parse a

PKCS

\#12 Certificate Store into an array

# Description

    bool openssl_pkcs12_read(string $pkcs12, array $certificates, string $passphrase)

`openssl_pkcs12_read` parses the PKCS#12 certificate store supplied by `pkcs12` into an array named `certificates`.

# Parameters

`pkcs12`  
The certificate store contents, not its file name.

`certificates`  
On success, this will hold the Certificate Store Data.

`passphrase`  
Encryption password for unlocking the PKCS#12 file.

# Return Values

# Examples

<div class="example">

<div class="title">

`openssl_pkcs12_read` example

</div>

```
<?php
if (!$cert_store = file_get_contents("/certs/file.p12")) {
    echo "Error: Unable to read the cert file\n";
    exit;
}

if (openssl_pkcs12_read($cert_store, $cert_info, "my_secret_pass")) {
    echo "Certificate Information\n";
    print_r($cert_info);
} else {
    echo "Error: Unable to read the cert store.\n";
    exit;
}
?>

   
```

</div>
