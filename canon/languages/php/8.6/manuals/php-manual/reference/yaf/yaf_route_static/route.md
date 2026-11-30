<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_route_static/route.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Route_Static::route

Route a request

# Description

    bool Yaf_Route_Static::route(Yaf_Request_Abstract $request)

Route the request according to the PATH_INFO style URI: the first path segment is treated as the module name only if it is one of the registered modules, otherwise the segments are mapped to the controller and the action in order. The remaining segments become request parameters.

For example, with no module named `foo`, `/foo/bar/age/10` routes to the controller `Foo`, the action `bar`, with a parameter `age` of `10`.

# Parameters

`request`  
The `Yaf_Request_Abstract` instance to route.

# Return Values

Always returns `true`.

# Examples

<div class="example">

<div class="title">

Yaf_Route_Static::route example

</div>

```
<?php
$request = new Yaf_Request_Http("/product/detail/id/10");

/* the static route is the default route of Yaf_Router,
 * registered under the name "_default" */
$route = Yaf_Dispatcher::getInstance()->getRouter()->getRoute("_default");
var_dump($route->route($request));

var_dump($request->getControllerName());
var_dump($request->getActionName());
var_dump($request->getParam("id"));
?>

   
```

    bool(true)
    string(7) "product"
    string(6) "detail"
    string(2) "10"

       

</div>

# See Also

Yaf_Route_Static::match

Yaf_Route_Static::assemble
