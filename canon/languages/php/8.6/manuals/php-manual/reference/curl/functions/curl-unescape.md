<!-- Source: PHP Documentation, php/doc-en, reference/curl/functions/curl-unescape.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

curl_unescape

Decodes the given URL encoded string

# Description

    string curl_unescape(CurlHandle $handle, string $string)

This function decodes the given URL encoded string.

# Parameters

`string`  
The URL encoded string to be decoded.

# Return Values

Returns decoded string .

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`curl_unescape` example

</div>

```
<?php
// Create a curl handle
$ch = curl_init('http://example.com/redirect.php');

// Send HTTP request and follow redirections
curl_setopt($ch, CURLOPT_FOLLOWLOCATION, 1);
curl_exec($ch);

// Get the last effective URL
$effective_url = curl_getinfo($ch, CURLINFO_EFFECTIVE_URL);
// ie. "http://example.com/show_location.php?loc=M%C3%BCnchen"

// Decode the URL
$effective_url_decoded = curl_unescape($ch, $effective_url);
// "http://example.com/show_location.php?loc=München"
?>

    
```

</div>

# Notes

> [!NOTE]
> `curl_unescape` does not decode plus symbols (+) into spaces. `urldecode` does.

# See Also

`curl_escape`, `urlencode`, `urldecode`, `rawurlencode`, `rawurldecode`
