<!-- Source: PHP Documentation, php/doc-en, reference/oauth/oauth/setrsacertificate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OAuth::setRSACertificate

Set the RSA certificate

# Description

    mixed OAuth::setRSACertificate(string $cert)

Sets the RSA certificate.

# Parameters

`cert`  
The RSA certificate.

# Return Values

Returns `true` on success, or `false` on failure (e.g., the RSA certificate cannot be parsed.)

# Changelog

| Version          | Description |
|------------------|-------------|
| PECL oauth 1.0.0 |             |

# Examples

<div id="oauth.setrsacertificate.example" class="example">

<div class="title">

An OAuth::setRsaCertificate example

</div>

```
<?php
$consume = new OAuth('1234', '', OAUTH_SIG_METHOD_RSASHA1);

$consume->setRSACertificate(file_get_contents('test.pem'));
?>

   
```

</div>

# See Also

OAuth::setCaPath
