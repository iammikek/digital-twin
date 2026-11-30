<!-- Source: PHP Documentation, php/doc-en, reference/curl/functions/curl-close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

curl_close

Close a cURL session

# Description

    void curl_close(CurlHandle $handle)

Closes a cURL session and frees all resources. The cURL handle, `handle`, is also deleted.

# Parameters

# Return Values

# Changelog

| Version | Description                        |
|---------|------------------------------------|
| 8.5.0   | This function has been deprecated. |
| 8.0.0   | This function is a NOP now.        |

# Examples

<div class="example">

<div class="title">

Initializing a new cURL session and fetching a web page

</div>

```
<?php
// create a new cURL resource
$ch = curl_init();

// set URL and other appropriate options
curl_setopt($ch, CURLOPT_URL, "http://www.example.com/");
curl_setopt($ch, CURLOPT_HEADER, 0);

// grab URL and pass it to the browser
curl_exec($ch);

// close cURL resource, and free up system resources
curl_close($ch);
?>

    
```

</div>

# See Also

`curl_init`, `curl_multi_close`
