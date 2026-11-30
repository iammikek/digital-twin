<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-pkcs7-read.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_pkcs7_read

Export the PKCS7 file to an array of

PEM

certificates

# Description

    bool openssl_pkcs7_read(string $data, array $certificates)

# Parameters

`data`  
The string of data you wish to parse (p7b format).

`certificates`  
The array of PEM certificates from the p7b input data.

# Return Values

# Examples

<div class="example">

<div class="title">

Get a PEM array from a P7B file

</div>

```
<?php

$file = 'certs.p7b';

$f = file_get_contents($file);
$p7 = array();
$r = openssl_pkcs7_read($f, $p7);

if ($r === false) {
    printf("ERROR: %s is not a proper p7b file".PHP_EOL, $file);
        for($e = openssl_error_string(), $i = 0; $e; $e = openssl_error_string(), $i++)
            printf("SSL l%d: %s".PHP_EOL, $i, $e);
    exit(1);
}

print_r($p7);
?>

    
```

</div>

# See Also

`openssl_csr_sign`
