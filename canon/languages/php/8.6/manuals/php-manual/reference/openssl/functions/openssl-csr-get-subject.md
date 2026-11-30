<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-csr-get-subject.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_csr_get_subject

Returns the subject of a

CSR

# Description

    array openssl_csr_get_subject(OpenSSLCertificateSigningRequest $csr, [bool $short_names = true])

`openssl_csr_get_subject` returns subject distinguished name information encoded in the `csr` including fields commonName (CN), organizationName (O), countryName (C) etc.

# Parameters

`short_names`  
`short_names` controls how the data is indexed in the array - if `short_names` is `true` (the default) then fields will be indexed with the short name form, otherwise, the long name form will be used - e.g.: CN is the shortname form of commonName.

# Return Values

Returns an associative array with subject description, .

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `csr` accepts an `OpenSSLCertificateSigningRequest` instance now; previously, a `resource` of type `OpenSSL X.509 CSR` was accepted. |

# Examples

<div class="example">

<div class="title">

openssl_csr_get_subject() example

</div>

```
<?php
$subject = array(
    "countryName" => "CA",
    "stateOrProvinceName" => "Alberta",
    "localityName" => "Calgary",
    "organizationName" => "XYZ Widgets Inc",
    "organizationalUnitName" => "PHP Documentation Team",
    "commonName" => "Wez Furlong",
    "emailAddress" => "wez@example.com",
);
$private_key = openssl_pkey_new(array(
    "private_key_bits" => 2048,
    "private_key_type" => OPENSSL_KEYTYPE_RSA,
));
$configargs = array(
    'digest_alg' => 'sha512WithRSAEncryption'
);
$csr = openssl_csr_new($subject, $privkey, $configargs);
print_r(openssl_csr_get_subject($csr));
?>

    
```

    Array
    (
        [C] => CA
        [ST] => Alberta
        [L] => Calgary
        [O] => XYZ Widgets Inc
        [OU] => PHP Documentation Team
        [CN] => Wez Furlong
        [emailAddress] => wez@example.com
    )

        

</div>

# See Also

`openssl_csr_new`, `openssl_csr_get_public_key`, `openssl_x509_parse`
