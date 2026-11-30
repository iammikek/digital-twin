<!-- Source: PHP Documentation, php/doc-en, reference/openssl/functions/openssl-x509-verify.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

openssl_x509_verify

Verifies digital signature of x509 certificate against a public key

# Description

    int openssl_x509_verify(OpenSSLCertificate $certificate, OpenSSLAsymmetricKey $public_key)

`openssl_x509_verify` verifies that the `certificate` certificate was signed by the private key corresponding to public key `public_key`.

# Parameters

`public_key`  
`OpenSSLAsymmetricKey` - a key, returned by `openssl_pkey_get_public`

`string` - a PEM formatted key (e.g. `-----BEGIN PUBLIC KEY----- MIIBCgK...`)

# Return Values

Returns 1 if the signature is correct, 0 if it is incorrect, and -1 on error.

> [!WARNING]
> Both the success value and the error value are [truthy](#language.types.boolean.casting), so a plain truth test such as `if (openssl_x509_verify(...))` treats an error as a successful verification. The result must be compared strictly against `1`.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `certificate` accepts an `OpenSSLCertificate` instance now; previously, a `resource` of type `OpenSSL X.509` was accepted. |
| 8.0.0 | `public_key` accepts an `OpenSSLAsymmetricKey` or `OpenSSLCertificate` instance now; previously, a `resource` of type `OpenSSL key` or `OpenSSL X.509` was accepted. |

# Examples

<div class="example">

<div class="title">

`openssl_x509_verify` example

</div>

```
<?php
$hostname = "news.php.net";
$ssloptions = array(
    "capture_peer_cert" => true, 
    "capture_peer_cert_chain" => true, 
    "allow_self_signed"=> false, 
    "CN_match" => $hostname,
    "verify_peer" => true,
    "SNI_enabled" => true,
    "peer_name" => $hostname,
);
 
$ctx = stream_context_create( array("ssl" => $ssloptions) );
$result = stream_socket_client("ssl://$hostname:443", $errno, $errstr, 30, STREAM_CLIENT_CONNECT, $ctx);
$cont = stream_context_get_params($result);
$x509 = $cont["options"]["ssl"]["peer_certificate"];
$certparsed = openssl_x509_parse($x509);

foreach($cont["options"]["ssl"]["peer_certificate_chain"] as $chaincert)
{
    $chainparsed = openssl_x509_parse($chaincert);
    $chain_public_key = openssl_pkey_get_public($chaincert);
    $r = openssl_x509_verify($x509, $chain_public_key);
    if ($r === 1)
    {
        echo $certparsed['subject']['CN'];
        echo " was digitally signed by ";
        echo $chainparsed['subject']['CN']."\n";
    }
}
?>

    
```

</div>

# See Also

`openssl_verify`, `openssl_pkey_get_public`
