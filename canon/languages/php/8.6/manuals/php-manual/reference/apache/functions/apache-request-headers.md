<!-- Source: PHP Documentation, php/doc-en, reference/apache/functions/apache-request-headers.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

apache_request_headers

Fetch all HTTP request headers

# Description

    array apache_request_headers()

Fetches all HTTP request headers from the current request. Works in the Apache, LiteSpeed, FastCGI, CLI, and FPM webservers.

# Parameters

# Return Values

An associative array of all the HTTP headers in the current request.

# Changelog

| Version | Description                                     |
|---------|-------------------------------------------------|
| 7.3.0   | This function became available in the FPM SAPI. |

# Examples

<div class="example">

<div class="title">

`apache_request_headers` example

</div>

```
<?php
$headers = apache_request_headers();

foreach ($headers as $header => $value) {
    echo "$header: $value <br />\n";
}
?>

    
```

    Accept: */*
    Accept-Language: en-us
    Accept-Encoding: gzip, deflate
    User-Agent: Mozilla/4.0
    Host: www.example.com
    Connection: Keep-Alive

        

</div>

# Notes

> [!NOTE]
> You can also get at the value of the common CGI variables by reading them from the environment, which works whether or not you are using PHP as an Apache module. Use `phpinfo` to see a list of all of the available [environment variables](#language.variables.predefined).

# See Also

`apache_response_headers`
