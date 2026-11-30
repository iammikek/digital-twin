<!-- Source: PHP Documentation, php/doc-en, reference/curl/functions/curl-pause.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

curl_pause

Pause and unpause a connection

# Description

    int curl_pause(CurlHandle $handle, int $flags)

Pause or unpause a cURL session. A session can be paused while a transfer is in progress, in either the read, write or both directions, by calling this function from a callback registered with `curl_setopt`.

# Parameters

`flags`  
One of `CURLPAUSE_*` constants.

# Return Values

Returns an error code (`CURLE_OK` for no error).

# Changelog

| Version | Description |
|---------|-------------|
