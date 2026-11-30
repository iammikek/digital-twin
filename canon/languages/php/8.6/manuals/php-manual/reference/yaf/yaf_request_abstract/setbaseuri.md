<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/setbaseuri.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::setBaseUri

Set base URI

# Description

    Yaf_Request_Abstract Yaf_Request_Abstract::setBaseUri(string $uir)

Set base URI, base URI is used when doing routing, in routing phase request URI is used to route a request, while base URI is used to skip the leading part(base URI) of request URI. That is, if comes a request with request URI a/b/c, then if you set base URI to "a/b", only "/c" will be used in routing phase.

> [!NOTE]
> generally, you don't need to set this, Yaf will determine it automatically.

# Parameters

`uir`  
base URI

# Return Values

Returns the request object itself on success, or `false` on failure.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::setBaseUri example

</div>

```
<?php
$request = new Yaf_Request_Simple("GET", "Index", "Product", "View");

// The application lives under /myapp,
// requests come in as /myapp/product/view
$request->setBaseUri("/myapp");
$request->setRequestUri("/myapp/product/view");

var_dump($request->getBaseUri());
var_dump($request->getRequestUri());
?>
   
```

    string(6) "/myapp"
    string(19) "/myapp/product/view"

       

</div>

# See Also

Yaf_Request_Abstract::getBaseUri

Yaf_Request_Abstract::setRequestUri

Yaf_Request_Abstract::getRequestUri
