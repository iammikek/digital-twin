<!-- Source: PHP Documentation, php/doc-en, reference/apache/functions/apache-response-headers.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

apache_response_headers

Fetch all HTTP response headers

# Description

    array apache_response_headers()

Fetch all HTTP response headers. Works in the Apache, LiteSpeed, FastCGI, CLI, and FPM webservers.

# Parameters

# Return Values

An array of all Apache response headers on success.

# Examples

<div class="example">

<div class="title">

`apache_response_headers` example

</div>

```
<?php
print_r(apache_response_headers());
?>

    
```

    Array
    (
        [Accept-Ranges] => bytes
        [X-Powered-By] => PHP/4.3.8
    )

        

</div>

# See Also

`apache_request_headers`, `headers_sent`, `headers_list`
