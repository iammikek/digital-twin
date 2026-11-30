<!-- Source: PHP Documentation, php/doc-en, reference/oauth/functions/oauth-get-sbs.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

oauth_get_sbs

Generate a Signature Base String

# Description

    string oauth_get_sbs(string $http_method, string $uri, [array $request_parameters])

Generates a Signature Base String according to pecl/oauth.

# Parameters

`http_method`  
The HTTP method.

`uri`  
URI to encode.

`request_parameters`  
Array of request parameters.

# Return Values

Returns a Signature Base String.
