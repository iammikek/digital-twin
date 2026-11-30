<!-- Source: PHP Documentation, php/doc-en, reference/curl/functions/curl-multi-getcontent.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

curl_multi_getcontent

Return the content of a cURL handle if

CURLOPT_RETURNTRANSFER

is set

# Description

    string curl_multi_getcontent(CurlHandle $handle)

If `CURLOPT_RETURNTRANSFER` is an option that is set for a specific handle, then this function will return the content of that cURL handle in the form of a string.

# Parameters

# Return Values

Return the content of a cURL handle if `CURLOPT_RETURNTRANSFER` is set or `null` if not set.

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`curl_multi_init`
