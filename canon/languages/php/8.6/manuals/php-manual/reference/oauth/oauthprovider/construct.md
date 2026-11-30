<!-- Source: PHP Documentation, php/doc-en, reference/oauth/oauthprovider/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OAuthProvider::\_\_construct

Constructs a new OAuthProvider object

# Description

    OAuthProvider::__construct([array $params_array])

Initiates a new `OAuthProvider` `object`.

# Parameters

`params_array`  
Setting these optional parameters is limited to the [CLI SAPI](#features.commandline).

# Return Values

An `OAuthProvider` `object`.

# Examples

<div class="example">

<div class="title">

`OAuthProvider::__construct` example

</div>

```
<?php
try {

    $op = new OAuthProvider();

    // Uses user-defined callback functions
    $op->consumerHandler(array($this, 'lookupConsumer'));
    $op->timestampNonceHandler(array($this, 'timestampNonceChecker'));
    $op->tokenHandler(array($this, 'myTokenHandler'));

    // Ignore the foo_uri parameter
    $op->setParam('foo_uri', NULL);

    // No token needed for this end point
    $op->setRequestTokenPath('/v1/oauth/request_token');

    $op->checkOAuthRequest();

} catch (OAuthException $e) {

    echo OAuthProvider::reportProblem($e);
}
?>

   
```

</div>

# See Also

OAuthProvider::setParam
