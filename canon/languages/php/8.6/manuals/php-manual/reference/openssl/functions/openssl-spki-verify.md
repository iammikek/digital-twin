<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-spki-verify.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_spki_verify

Verifies a signed public key and challenge

# Description

    bool openssl_spki_verify(string $spki)

Validates the supplied signed public key and challenge

# Parameters

`spki`  
Expects a valid signed public key and challenge

# Return Values

# Errors/Exceptions

Emits an `E_WARNING` level error if an invalid argument is passed via the `spki` parameter.

# Examples

<div id="openssl_spki_verify.example.basic" class="example">

<div class="title">

`openssl_spki_verify` example

</div>

Validates an existing signed public key and challenge

```
<?php
$pkey = openssl_pkey_new();
$spkac = openssl_spki_new($pkey, 'challenge string');

if (openssl_spki_verify(preg_replace('/SPKAC=/', '', $spkac))) {
    echo $spkac;
} else {
    echo "SPKAC validation failed";
}
?>

   
```

</div>

<div id="openssl_spki_verify.example.keygen" class="example">

<div class="title">

`openssl_spki_verify` example from \<keygen\>

</div>

Validates an existing signed public key and challenge issued from the \<keygen\> element

```
<?php
if (openssl_spki_verify(preg_replace('/SPKAC=/', '', $_POST['spkac']))) {
    echo $spkac;
} else {
    echo "SPKAC validation failed";
}
?>
<keygen name="spkac" challenge="challenge string" keytype="RSA">

   
```

</div>

# See Also

`openssl_spki_new`, `openssl_spki_export_challenge`, `openssl_spki_export`, `openssl_get_md_methods`, `openssl_csr_new`, `openssl_csr_sign`
