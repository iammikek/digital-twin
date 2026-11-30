<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_route_rewrite/route.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Route_Rewrite::route

Route a request

# Description

    bool Yaf_Route_Rewrite::route(Yaf_Request_Abstract $request)

Route the request by matching the URI against the match pattern given to the constructor. When it matches, the module, controller and action are taken from the route array, where a value starting with a colon is resolved from the matched variables.

# Parameters

`request`  
The `Yaf_Request_Abstract` instance to route.

# Return Values

Returns `true` if the URI matches, `false` otherwise, which makes the router try the next route.

# Examples

<div class="example">

<div class="title">

Yaf_Route_Rewrite::route example

</div>

```
<?php
/* assume the request URI is "/product/php-book" */
$request = new Yaf_Request_Http("/product/php-book");

$route = new Yaf_Route_Rewrite(
    "/product/:name",             // match a URI leading "/product"
    array(
        'controller' => "product", // route to the product controller
    ),
    array()                        // no default values
);

var_dump($route->route($request));

var_dump($request->getControllerName());
var_dump($request->getParam("name"));
?>

   
```

    bool(true)
    string(7) "product"
    string(8) "php-book"

       

</div>

# See Also

Yaf_Route_Rewrite::\_\_construct

Yaf_Route_Rewrite::match

Yaf_Route_Rewrite::assemble
