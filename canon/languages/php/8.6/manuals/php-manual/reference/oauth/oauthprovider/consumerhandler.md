<!-- Source: PHP Documentation, php/doc-en, reference/oauth/oauthprovider/consumerhandler.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OAuthProvider::consumerHandler

Set the consumerHandler handler callback

# Description

    void OAuthProvider::consumerHandler(callable $callback_function)

Sets the consumer handler callback, which will later be called with OAuthProvider::callConsumerHandler.

# Parameters

`callback_function`  
The `callable` functions name.

# Return Values

# Examples

<div class="example">

<div class="title">

Example OAuthProvider::consumerHandler callback

</div>

```
<?php
function lookupConsumer($provider) {

    if ($provider->consumer_key === 'unknown') {
        return OAUTH_CONSUMER_KEY_UNKNOWN;
    } else if($provider->consumer_key == 'blacklisted' || $provider->consumer_key === 'throttled') {
        return OAUTH_CONSUMER_KEY_REFUSED;
    }

    $provider->consumer_secret = "the_consumers_secret";

    return OAUTH_OK;
}
?>

   
```

</div>

# See Also

OAuthProvider::callConsumerHandler
