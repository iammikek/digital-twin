<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/setrequesturi.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::setRequestUri

Set the request URI

# Description

    Yaf_Request_Abstract Yaf_Request_Abstract::setRequestUri(string $uri)

Set the request URI, overriding the one detected from the environment.

This is useful when dispatching manually, e.g. in tests, with a URI that differs from the real one.

# Parameters

`uri`  
The request URI to set.

# Return Values

Returns the request object itself.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::setRequestUri example

</div>

```
<?php
$request = new Yaf_Request_Simple("CLI", "Index", "Index", "Index");

// Dispatch manually against a URI that differs from the real one
$request->setRequestUri("/product/view/id/17");

var_dump($request->getRequestUri());
?>
   
```

    string(19) "/product/view/id/17"

       

</div>

# See Also

Yaf_Request_Abstract::getRequestUri

Yaf_Request_Abstract::setBaseUri

Yaf_Request_Abstract::getBaseUri
