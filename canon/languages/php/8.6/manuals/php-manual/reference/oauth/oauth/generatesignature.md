<!-- Source: PHP Documentation, php/doc-en, reference/oauth/oauth/generatesignature.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OAuth::generateSignature

Generate a signature

# Description

    string OAuth::generateSignature(string $http_method, string $url, [mixed $extra_parameters])

Generate a signature based on the final HTTP method, URL and a string/array of parameters.

# Parameters

`http_method`  
HTTP method for request

`url`  
URL for request

`extra_parameters`  
String or array of additional parameters.

# Return Values

A string containing the generated signature
