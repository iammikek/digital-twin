<!-- Source: PHP Documentation, php/doc-en, reference/oauth/oauthprovider/tokenhandler.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OAuthProvider::tokenHandler

Set the tokenHandler handler callback

# Description

    void OAuthProvider::tokenHandler(callable $callback_function)

Sets the token handler callback, which will later be called with OAuthProvider::callTokenHandler.

# Parameters

`callback_function`  
The `callable` functions name.

# Return Values

# Examples

<div class="example">

<div class="title">

Example OAuthProvider::tokenHandler callback

</div>

```
<?php
function tokenHandler($provider) {

    if ($provider->token === 'rejected') {
        return OAUTH_TOKEN_REJECTED;
    } elseif ($provider->token === 'revoked') {
        return OAUTH_TOKEN_REVOKED;
    }

    $provider->token_secret = "the_tokens_secret";
    return OAUTH_OK;
}
?>

   
```

</div>

# See Also

OAuthProvider::callTokenHandler
