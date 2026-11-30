<!-- Source: PHP Documentation, php/doc-en, reference/curl/functions/curl-share-errno.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

curl_share_errno

Return the last share curl error number

# Description

    int curl_share_errno(CurlShareHandle $share_handle)

Return an integer containing the last share curl error number.

# Parameters

# Return Values

Returns an integer containing the last share curl error number.

# Changelog

| Version | Description                                        |
|---------|----------------------------------------------------|
| 8.0.0   | The function no longer returns `false` on failure. |

# See Also

curl_errno
