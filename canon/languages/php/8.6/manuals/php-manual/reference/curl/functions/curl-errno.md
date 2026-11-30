<!-- Source: PHP Documentation, php/doc-en, reference/curl/functions/curl-errno.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

curl_errno

Return the last error number

# Description

    int curl_errno(CurlHandle $handle)

Returns the error number for the last cURL operation.

# Parameters

# Return Values

Returns the error number or `0` (zero) if no error occurred.

> [!NOTE]
> When a `CurlHandle` is executed via `curl_multi_exec`, this function returns `0` until `curl_multi_info_read` has returned the message for that handle. The error code for each individual handle is available as the `result` key returned by `curl_multi_info_read`.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`curl_errno` example

</div>

```
<?php
// Create a curl handle to a non-existing location
$ch = curl_init('http://404.php.net/');

// Execute
curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
curl_exec($ch);

// Check if any error occurred
if(curl_errno($ch))
{
    echo 'Curl error: ' . curl_error($ch);
}
?>

    
```

</div>

# See Also

`curl_error`, `curl_multi_info_read`, [Curl error codes](https://curl.haxx.se/libcurl/c/libcurl-errors.html)
