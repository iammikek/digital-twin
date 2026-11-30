<!-- Source: PHP Documentation, php/doc-en, reference/oauth/oauthprovider/timestampnoncehandler.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OAuthProvider::timestampNonceHandler

Set the timestampNonceHandler handler callback

# Description

    void OAuthProvider::timestampNonceHandler(callable $callback_function)

Sets the timestamp nonce handler callback, which will later be called with OAuthProvider::callTimestampNonceHandler. Errors related to timestamp/nonce are thrown to this callback.

# Parameters

`callback_function`  
The `callable` functions name.

# Return Values

# Examples

<div class="example">

<div class="title">

Example OAuthProvider::timestampNonceHandler callback

</div>

```
<?php
function timestampNonceChecker($provider) {

    if ($provider->nonce === 'bad') {
        return OAUTH_BAD_NONCE;
    } elseif ($provider->timestamp == '0') {
        return OAUTH_BAD_TIMESTAMP;
    }

    return OAUTH_OK;
}
?>

   
```

</div>

# See Also

OAuthProvider::callTimestampNonceHandler
