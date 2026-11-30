<!-- Source: PHP Documentation, php/doc-en, reference/curl/functions/curl-reset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

curl_reset

Reset all options of a libcurl session handle

# Description

    void curl_reset(CurlHandle $handle)

This function re-initializes all options set on the given cURL handle to the default values.

# Parameters

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`curl_reset` example

</div>

```
<?php
// Create a curl handle
$ch = curl_init();

// Set CURLOPT_USERAGENT option
curl_setopt($ch, CURLOPT_USERAGENT, "My test user-agent");

// Reset all previously set options
curl_reset($ch);

// Send HTTP request
curl_setopt($ch, CURLOPT_URL, 'http://example.com/');
curl_exec($ch); // the previously set user-agent will be not sent, it has been reset by curl_reset
?>

    
```

</div>

# Notes

> [!NOTE]
> `curl_reset` also resets the URL given as the `curl_init` parameter.

# See Also

`curl_setopt`
