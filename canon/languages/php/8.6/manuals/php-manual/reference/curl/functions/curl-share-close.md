<!-- Source: PHP Documentation, php/doc-en, reference/curl/functions/curl-share-close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

curl_share_close

Close a cURL share handle

# Description

    void curl_share_close(CurlShareHandle $share_handle)

Closes a cURL share handle and frees all resources.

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

`curl_share_setopt` example

</div>

This example will create a cURL share handle, add two cURL handles to it, and then run them with cookie data sharing.

```
<?php
// Create cURL share handle and set it to share cookie data
$sh = curl_share_init();
curl_share_setopt($sh, CURLSHOPT_SHARE, CURL_LOCK_DATA_COOKIE);

// Initialize the first cURL handle and assign the share handle to it
$ch1 = curl_init("http://example.com/");
curl_setopt($ch1, CURLOPT_SHARE, $sh);

// Execute the first cURL handle
curl_exec($ch1);

// Initialize the second cURL handle and assign the share handle to it
$ch2 = curl_init("http://php.net/");
curl_setopt($ch2, CURLOPT_SHARE, $sh);

// Execute the second cURL handle
//  all cookies from $ch1 handle are shared with $ch2 handle
curl_exec($ch2);

// Close the cURL share handle
curl_share_close($sh);
?>

    
```

</div>

# See Also

`curl_share_init`
