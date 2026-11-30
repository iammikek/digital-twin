<!-- Source: PHP Documentation, php/doc-en, reference/curl/functions/curl-escape.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

curl_escape

URL encodes the given string

# Description

    string curl_escape(CurlHandle $handle, string $string)

This function URL encodes the given string according to [RFC 3986](https://datatracker.ietf.org/doc/html/rfc3986).

# Parameters

`string`  
The string to be encoded.

# Return Values

Returns escaped string.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`curl_escape` example

</div>

```
<?php

// Create a curl handle
$ch = curl_init();

// Escape a string used as a GET parameter
$location = curl_escape($ch, 'Hofbräuhaus / München');
// Result: Hofbr%C3%A4uhaus%20%2F%20M%C3%BCnchen

// Compose an URL with the escaped string
$url = "http://example.com/add_location.php?location={$location}";
// Result: http://example.com/add_location.php?location=Hofbr%C3%A4uhaus%20%2F%20M%C3%BCnchen

// Set options and send HTTP request
curl_setopt($ch, CURLOPT_URL, $url);
curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
curl_exec($ch);

?>

    
```

</div>

# See Also

`curl_unescape`, `urlencode`, `rawurlencode`, [RFC 3986](https://datatracker.ietf.org/doc/html/rfc3986)
