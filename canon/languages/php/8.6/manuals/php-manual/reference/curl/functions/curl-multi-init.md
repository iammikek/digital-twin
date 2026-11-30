<!-- Source: PHP Documentation, php/doc-en, reference/curl/functions/curl-multi-init.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

curl_multi_init

Returns a new cURL multi handle

# Description

    CurlMultiHandle curl_multi_init()

Allows the processing of multiple cURL handles asynchronously.

# Parameters

# Return Values

Returns a cURL multi handle.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | On success, this function returns a `CurlMultiHandle` instance now; previously, a `resource` was returned. |

# See Also

`curl_init`, `curl_multi_close`
