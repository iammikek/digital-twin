<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/setSignatureAlgorithm.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::setSignatureAlgorithm

Set the signature algorithm for a phar and apply it

# Description

    void Phar::setSignatureAlgorithm(int $algo, [string $privateKey = null])

set the signature algorithm for a phar and apply it. The signature algorithm must be one of `Phar::MD5`, `Phar::SHA1`, `Phar::SHA256`, `Phar::SHA512`, or `Phar::OPENSSL`.

Note that all executable phar archives have a signature created automatically, `SHA256` by default (`SHA1` prior to PHP 8.1.0). data tar- or zip-based archives (archives created with the `PharData` class) must have their signature created and set explicitly via `Phar::setSignatureAlgorithm`.

# Parameters

`algo`  
One of `Phar::MD5`, `Phar::SHA1`, `Phar::SHA256`, `Phar::SHA512`, or `Phar::OPENSSL`

`privateKey`  
The contents of an OpenSSL private key, as extracted from a certificate or OpenSSL key file:

```
        
<?php
$p = new Phar('archive.phar');
$private = openssl_pkey_get_private(file_get_contents('private.pem'));
$pkey = '';
openssl_pkey_export($private, $pkey);
$p->setSignatureAlgorithm(Phar::OPENSSL, $pkey);
?>
        
       
```

See [phar introduction](#phar.using) for instructions on naming and placement of the public key file.

# Return Values

# Errors/Exceptions

Throws `UnexpectedValueException` for many errors, and a `PharException` if any problems occur flushing changes to disk.

# Changelog

| Version | Description                   |
|---------|-------------------------------|
| 8.0.0   | `privateKey` is now nullable. |

# See Also

`Phar::getSupportedSignatures`, `Phar::getSignature`
