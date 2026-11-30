<!-- Source: PHP Documentation, php/doc-en, reference/curl/functions/curl-copy-handle.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

curl_copy_handle

Copy a cURL handle along with all of its preferences

# Description

    CurlHandle curl_copy_handle(CurlHandle $handle)

Copies a cURL handle keeping the same preferences.

# Parameters

# Return Values

Returns a new cURL handle, .

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | On success, this function returns a `CurlHandle` instance now; previously, a `resource` was returned. |

# Examples

<div class="example">

<div class="title">

Copying a cURL handle

</div>

```
<?php
// create a new cURL resource
$ch = curl_init();

// set URL and other appropriate options
curl_setopt($ch, CURLOPT_URL, 'http://www.example.com/');
curl_setopt($ch, CURLOPT_HEADER, 0);

// copy the handle
$ch2 = curl_copy_handle($ch);

// grab URL (http://www.example.com/) and pass it to the browser
curl_exec($ch2);
?>

    
```

</div>
