<!-- Source: PHP Documentation, php/doc-en, reference/oauth/oauth/setnonce.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OAuth::setNonce

Set the nonce for subsequent requests

# Description

    mixed OAuth::setNonce(string $nonce)

Sets the nonce for all subsequent requests.

# Parameters

`nonce`  
The value for oauth_nonce.

# Return Values

Returns `true` on success, or `false` if the `nonce` is considered invalid.

# Changelog

| Version          | Description |
|------------------|-------------|
| PECL oauth 1.0.0 |             |

# See Also

OAuth::setToken

OAuth::setAuthType

OAuth::setVersion
