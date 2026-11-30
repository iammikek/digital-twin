<!-- Source: PHP Documentation, php/doc-en, reference/oauth/oauth/settoken.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OAuth::setToken

Sets the token and secret

# Description

    bool OAuth::setToken(string $token, string $token_secret)

Set the token and secret for subsequent requests.

# Parameters

`token`  
The OAuth token.

`token_secret`  
The OAuth token secret.

# Return Values

`true`

# Examples

<div class="example">

<div class="title">

`OAuth::setToken` example

</div>

```
<?php
$oauth = new OAuth(OAUTH_CONSUMER_KEY,OAUTH_CONSUMER_SECRET);
$oauth->setToken("token","token-secret");
?>

   
```

</div>
