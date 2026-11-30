<!-- Source: PHP Documentation, php/doc-en, reference/apache/functions/getallheaders.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

getallheaders

Fetch all HTTP request headers

# Description

    array getallheaders()

Fetches all HTTP headers from the current request.

This function is an alias for `apache_request_headers`. Please read the `apache_request_headers` documentation for more information on how this function works.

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

`getallheaders` example

</div>

```
<?php

foreach (getallheaders() as $name => $value) {
    echo "$name: $value\n";
}

?>

    
```

</div>

# See Also

`apache_response_headers`
