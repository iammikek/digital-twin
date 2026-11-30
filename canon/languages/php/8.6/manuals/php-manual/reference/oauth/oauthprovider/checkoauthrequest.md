<!-- Source: PHP Documentation, php/doc-en, reference/oauth/oauthprovider/checkoauthrequest.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OAuthProvider::checkOAuthRequest

Check an oauth request

# Description

    void OAuthProvider::checkOAuthRequest([string $uri], [string $method])

Checks an OAuth request.

# Parameters

`uri`  
The optional URI, or endpoint.

`method`  
The HTTP method. Optionally pass in one of the `OAUTH_HTTP_METHOD_*` OAuth constants.

# Return Values

# Errors/Exceptions

Emits an `E_ERROR` level error if the HTTP method cannot be detected.

# See Also

OAuthProvider::reportProblem
