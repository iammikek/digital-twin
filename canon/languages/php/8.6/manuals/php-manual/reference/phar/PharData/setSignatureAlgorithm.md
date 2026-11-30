<!-- Source: PHP Documentation, php/doc-en, reference/phar/PharData/setSignatureAlgorithm.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PharData::setSignatureAlgorithm

Set the signature algorithm for a phar and apply it

# Description

    void PharData::setSignatureAlgorithm(int $algo, [string $privateKey = null])

Set the signature algorithm for a phar and apply it. The signature algorithm must be one of `Phar::MD5`, `Phar::SHA1`, `Phar::SHA256`, `Phar::SHA512`, or `Phar::OPENSSL`.

# Parameters

`algo`  
One of `Phar::MD5`, `Phar::SHA1`, `Phar::SHA256`, `Phar::SHA512`, or `Phar::OPENSSL`

`privateKey`  
The contents of an OpenSSL private key, as extracted from a certificate or OpenSSL key file:

```
        
<?php
$p = new PharData('archive.tar');
$private = openssl_pkey_get_private(file_get_contents('private.pem'));
$pkey = '';
openssl_pkey_export($private, $pkey);
$p->setSignatureAlgorithm(Phar::OPENSSL, $pkey);
?>
        
       
```

See [phar introduction](#phar.using) for instructions on naming and placement of the public key file.

# Return Values

# Errors/Exceptions

Throws `UnexpectedValueException` for many errors, `BadMethodCallException` if called for a zip- or a tar-based phar archive, and a `PharException` if any problems occur flushing changes to disk.

# Changelog

| Version | Description                   |
|---------|-------------------------------|
| 8.0.0   | `privateKey` is now nullable. |

# See Also

`Phar::getSupportedSignatures`, `Phar::getSignature`
