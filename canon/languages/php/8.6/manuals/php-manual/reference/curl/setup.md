<!-- Source: PHP Documentation, php/doc-en, reference/curl/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

In order to use PHP's cURL functions you need to install the [libcurl](https://curl.haxx.se/) package. PHP requires libcurl version 7.10.5 or later. As of PHP 7.3.0, version 7.15.5 or later is required. As of PHP 8.0.0, version 7.29.0 or later is required. As of PHP 8.4.0, version 7.61.0 or later is required.

## Resource Types

Prior to PHP 8.0.0, this extension defined three resource types: a `curl` handle, a `curl_multi` handle, and a `curl_share` handle.
