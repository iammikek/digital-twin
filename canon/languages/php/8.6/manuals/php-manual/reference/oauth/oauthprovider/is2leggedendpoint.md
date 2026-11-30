<!-- Source: PHP Documentation, php/doc-en, reference/oauth/oauthprovider/is2leggedendpoint.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OAuthProvider::is2LeggedEndpoint

is2LeggedEndpoint

# Description

    void OAuthProvider::is2LeggedEndpoint(mixed $params_array)

The 2-legged flow, or request signing. It does not require a token.

# Parameters

`params_array`  

# Return Values

An `OAuthProvider` `object`.

# Examples

<div class="example">

<div class="title">

`OAuthProvider::is2LeggedEndpoint` example

</div>

```
<?php

$provider = new OAuthProvider();

$provider->is2LeggedEndpoint(true);

?>

   
```

</div>

# See Also

OAuthProvider::\_\_construct
