<!-- Source: PHP Documentation, php/doc-en, reference/curl/functions/curl-share-strerror.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

curl_share_strerror

Return string describing the given error code

# Description

    string curl_share_strerror(int $error_code)

Returns a text error message describing the given error code.

# Parameters

`error_code`  
One of the [cURL error codes](https://curl.haxx.se/libcurl/c/libcurl-errors.html) constants.

# Return Values

Returns the error description. For an unknown error code this is `"CURLSHcode unknown"`.

# See Also

curl_share_errno

curl_strerror
