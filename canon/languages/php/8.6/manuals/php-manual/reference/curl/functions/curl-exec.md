<!-- Source: PHP Documentation, php/doc-en, reference/curl/functions/curl-exec.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

curl_exec

Perform a cURL session

# Description

    string curl_exec(CurlHandle $handle)

Execute the given cURL session.

This function should be called after initializing a cURL session and all the options for the session are set.

# Parameters

# Return Values

On success, this function flushes the result directly to the `stdout` and returns `true`, . However, if the `CURLOPT_RETURNTRANSFER` option is [set](#function.curl-setopt), it will return the result on success, `false` on failure.

If `CURLOPT_FILE` or `CURLOPT_WRITEFUNCTION` is set, the result is written to that file or passed to that callback instead, nothing is written to `stdout`, and `true` is returned on success. Whichever of these options and `CURLOPT_RETURNTRANSFER` was set last decides where the result goes.

> [!NOTE]
> Note that response status codes which indicate errors (such as `404 Not found`) are not regarded as failure. `curl_getinfo` can be used to check for these.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Fetching a web page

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
?>

    
```

</div>

# See Also

`curl_multi_exec`
