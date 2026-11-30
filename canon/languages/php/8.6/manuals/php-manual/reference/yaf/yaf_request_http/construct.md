<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_http/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Http::\_\_construct

Constructor of Yaf_Request_Http

# Description

public

Yaf_Request_Http::\_\_construct

string

request_uri

string

base_uri

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

Yaf_Request_Http::\_\_construct example

</div>

```
<?php
/**
 * Build a http request explicitly with an URI and a base URI.
 *
 * If the request URI is omitted, it is retrieved from the usual
 * $_SERVER variables ($_SERVER["PATH_INFO"], $_SERVER["REQUEST_URI"], ...).
 */
$request = new Yaf_Request_Http("/product/detail/id/10", "/product");

var_dump($request->getMethod());
var_dump($request->getRequestUri());
var_dump($request->getBaseUri());
?>

   
```

    string(3) "GET"
    string(21) "/product/detail/id/10"
    string(8) "/product"

       

</div>

# See Also

Yaf_Request_Simple

Yaf_Request_Abstract::getMethod

Yaf_Request_Abstract::getRequestUri
