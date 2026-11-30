<!-- Source: PHP Documentation, php/doc-en, reference/curl/functions/curl-strerror.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

curl_strerror

Return string describing the given error code

# Description

    string curl_strerror(int $error_code)

Returns a text error message describing the given error code.

# Parameters

`error_code`  
One of the [cURL error codes](https://curl.haxx.se/libcurl/c/libcurl-errors.html) constants.

# Return Values

Returns the error description. For an unknown error code this is `"Unknown error"`.

# Examples

<div class="example">

<div class="title">

`curl_errno` example

</div>

```
<?php
// Create a curl handle with a misspelled protocol in URL
$ch = curl_init("htp://example.com/");

// Send request
curl_exec($ch);

// Check for errors and display the error message
if($errno = curl_errno($ch)) {
    $error_message = curl_strerror($errno);
    echo "cURL error ({$errno}):\n {$error_message}";
}
?>

    
```

    cURL error (1):
     Unsupported protocol

        

</div>

# See Also

`curl_errno`, `curl_error`, [Curl error codes](https://curl.haxx.se/libcurl/c/libcurl-errors.html)
