<!-- Source: PHP Documentation, php/doc-en, reference/curl/functions/curl-multi-close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

curl_multi_close

Remove all cURL handles from a multi handle

# Description

    void curl_multi_close(CurlMultiHandle $multi_handle)

Removes all `CurlHandle`s attached to the `CurlMultiHandle`, as if `curl_multi_remove_handle` was called for each of them.

Prior to PHP 8.0.0 this function also closed the cURL multi handle resource, making it unusable.

# Parameters

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`curl_multi_init`
