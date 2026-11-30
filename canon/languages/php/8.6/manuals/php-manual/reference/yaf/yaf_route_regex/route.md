<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_route_regex/route.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Route_Regex::route

Route a request

# Description

    bool Yaf_Route_Regex::route(Yaf_Request_Abstract $request)

Route the request with a regular expression: the URI is matched against the pattern given to the constructor, and the route result (the module, controller and action) is taken from the captured variables, mapped by the map parameter.

# Parameters

`request`  
The `Yaf_Request_Abstract` instance to route.

# Return Values

Returns `true` if the URI matches, `false` otherwise, which makes the router try the next route.

# Examples

<div class="example">

<div class="title">

Yaf_Route_Regex::route example

</div>

```
<?php
/* assume the request URI is "/product/php-book" */
$request = new Yaf_Request_Http("/product/php-book");

$route = new Yaf_Route_Regex(
    "#^/product/([^/]+)/?$#", // match a URI leading "/product"
    array(
        'controller' => "product", // route to the product controller
    ),
    array(
        1 => "name", // $request->getParam("name") will be "php-book"
    )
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

Yaf_Route_Regex::\_\_construct

Yaf_Route_Regex::match

Yaf_Route_Regex::assemble
