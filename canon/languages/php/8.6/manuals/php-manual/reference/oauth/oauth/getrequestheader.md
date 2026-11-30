<!-- Source: PHP Documentation, php/doc-en, reference/oauth/oauth/getrequestheader.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OAuth::getRequestHeader

Generate OAuth header string signature

# Description

    string OAuth::getRequestHeader(string $http_method, string $url, [mixed $extra_parameters])

Generate OAuth header string signature based on the final HTTP method, URL and a string/array of parameters

# Parameters

`http_method`  
HTTP method for request.

`url`  
URL for request.

`extra_parameters`  
String or array of additional parameters.

# Return Values

A string containing the generated request header
