<!-- Source: PHP Documentation, php/doc-en, reference/curl/functions/curl-multi-errno.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

curl_multi_errno

Return the last multi curl error number

# Description

    int curl_multi_errno(CurlMultiHandle $multi_handle)

Return an integer containing the last multi curl error number.

# Parameters

# Return Values

Return an integer containing the last multi curl error number.

# Changelog

| Version | Description                                        |
|---------|----------------------------------------------------|
| 8.0.0   | The function no longer returns `false` on failure. |

# See Also

curl_errno
