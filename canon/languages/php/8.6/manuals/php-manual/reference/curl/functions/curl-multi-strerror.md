<!-- Source: PHP Documentation, php/doc-en, reference/curl/functions/curl-multi-strerror.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

curl_multi_strerror

Return string describing error code

# Description

    string curl_multi_strerror(int $error_code)

Returns a text error message describing the given `CURLM_*` error code.

# Parameters

`error_code`  
One of the `CURLM_*` constants.

# Return Values

Returns the error description. For an unknown error code this is `"Unknown error"`.

# See Also

`curl_strerror`, [cURL error codes](https://curl.haxx.se/libcurl/c/libcurl-errors.html)
