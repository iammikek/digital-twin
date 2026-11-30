<!-- Source: PHP Documentation, php/doc-en, reference/curl/functions/curl-init.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

curl_init

Initialize a cURL session

# Description

    CurlHandle curl_init([string $url = null])

Initializes a new session and returns a cURL handle.

# Parameters

`url`  
If provided, the `CURLOPT_URL` option will be set to its value. This can be set manually using the `curl_setopt` function.

> [!NOTE]
> The `file` protocol is disabled by cURL if [open_basedir](#ini.open-basedir) is set.

# Return Values

Returns a cURL handle on success, `false` on errors.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | On success, this function returns a `CurlHandle` instance now; previously, a `resource` was returned. |
| 8.0.0 | `url` is nullable now. |

# Examples

<div class="example">

<div class="title">

Initializing a new cURL session and fetching a web page

</div>

```
<?php

// Initializes a new cURL session
$ch = curl_init();

// Set URL and other appropriate options
curl_setopt($ch, CURLOPT_URL, "http://www.example.com/");
curl_setopt($ch, CURLOPT_HEADER, 0);

// Grab URL and pass it to the browser
curl_exec($ch);

?>

    
```

</div>

# See Also

`curl_multi_init`
