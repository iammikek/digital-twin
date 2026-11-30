<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_route_map/route.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Route_Map::route

Route a request

# Description

    bool Yaf_Route_Map::route(Yaf_Request_Abstract $request)

Route the request by mapping the whole URI to a controller name or an action name: the path segments of the URI are joined with underscores to form the name.

When the route was constructed with the controller prefer flag on, the result is set as the controller name, otherwise as the action name.

# Parameters

`request`  
The `Yaf_Request_Abstract` instance to route.

# Return Values

Always returns `true`. Note that the map route claims the request even when the URI is empty, in which case no name is set.

# Examples

<div class="example">

<div class="title">

Yaf_Route_Map::route example

</div>

```
<?php
$request = new Yaf_Request_Simple("CLI");
$request->setRequestUri("/product/foo/bar");

$route = new Yaf_Route_Map();
var_dump($route->route($request));
var_dump($request->getActionName());
?>

   
```

    bool(true)
    string(15) "product_foo_bar"

       

</div>

<div class="example">

<div class="title">

Yaf_Route_Map::route example

</div>

```
<?php
$request = new Yaf_Request_Simple("CLI");
$request->setRequestUri("/user/list/_/foo/22");

$route = new Yaf_Route_Map(true, "_");
var_dump($route->route($request));
var_dump($request->getControllerName());
var_dump($request->getParam("foo"));
?>

   
```

    bool(true)
    string(9) "User_List"
    string(2) "22"

       

</div>

# See Also

Yaf_Route_Map::\_\_construct

Yaf_Route_Map::assemble
