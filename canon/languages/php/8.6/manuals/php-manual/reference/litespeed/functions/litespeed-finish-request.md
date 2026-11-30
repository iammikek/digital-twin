<!-- Source: PHP Documentation, php/doc-en, reference/litespeed/functions/litespeed-finish-request.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

litespeed_finish_request

Flushes all response data to the client

# Description

    bool litespeed_finish_request()

This function flushes all response data to the client and finishes the request. This allows for time consuming tasks to be performed without leaving the connection to the client open.

# Parameters

# Return Values

# Changelog

| Version | Description                     |
|---------|---------------------------------|
| 7.2.18  | This function became available. |

# See Also

fastcgi_finish_request
