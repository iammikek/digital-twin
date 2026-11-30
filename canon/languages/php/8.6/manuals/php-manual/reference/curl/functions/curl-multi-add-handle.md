<!-- Source: PHP Documentation, php/doc-en, reference/curl/functions/curl-multi-add-handle.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

curl_multi_add_handle

Add a normal cURL handle to a cURL multi handle

# Description

    int curl_multi_add_handle(CurlMultiHandle $multi_handle, CurlHandle $handle)

Adds the `handle` handle to the multi handle `multi_handle`

# Parameters

# Return Values

Returns 0 on success, or one of the `CURLM_*` errors code.

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`curl_multi_remove_handle`, `curl_multi_init`, `curl_init`
