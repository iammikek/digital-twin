<!-- Source: PHP Documentation, php/doc-en, reference/curl/functions/curl-error.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

curl_error

Return a string containing the last error for the current session

# Description

    string curl_error(CurlHandle $handle)

Returns a clear text error message for the last cURL operation.

# Parameters

# Return Values

Returns the error message or `''` (the empty string) if no error occurred.

> [!NOTE]
> When a `CurlHandle` is executed via `curl_multi_exec`, this function returns `''` (the empty string) until `curl_multi_info_read` has returned the message for that handle. To retrieve the error string for each individual handle, pass the `result` key returned by `curl_multi_info_read` to `curl_strerror`.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`curl_error` example

</div>

```
<?php
// Create a curl handle to a non-existing location
$ch = curl_init('http://404.php.net/');
curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);

if(curl_exec($ch) === false)
{
    echo 'Curl error: ' . curl_error($ch);
}
else
{
    echo 'Operation completed without any errors';
}
?>

    
```

</div>

# See Also

`curl_errno`, `curl_strerror`, `curl_multi_info_read`, [Curl error codes](https://curl.haxx.se/libcurl/c/libcurl-errors.html)
