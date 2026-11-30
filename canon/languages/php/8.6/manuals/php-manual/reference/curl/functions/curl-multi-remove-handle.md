<!-- Source: PHP Documentation, php/doc-en, reference/curl/functions/curl-multi-remove-handle.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

curl_multi_remove_handle

Remove a handle from a set of cURL handles

# Description

    int curl_multi_remove_handle(CurlMultiHandle $multi_handle, CurlHandle $handle)

Removes a given `handle` from the given `multi_handle`. When the `handle` has been removed, it is again perfectly legal to run `curl_exec` on this handle. Removing the `handle` while being used, will effectively halt the transfer in progress involving that handle.

# Parameters

# Return Values

Returns 0 on success, or one of the `CURLM_*` error codes.

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`curl_init`, `curl_multi_init`, `curl_multi_add_handle`
