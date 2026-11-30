<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_router/route.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Router::route

Route a request

# Description

    bool Yaf_Router::route(Yaf_Request_Abstract $request)

Route the request with the registered routes.

Routes are tried in reverse order of registration. The first route that claims the request wins; the request is then marked as routed (see Yaf_Request_Abstract::setRouted) and the name of the winning route is recorded, which can be retrieved via Yaf_Router::getCurrentRoute.

The default route, registered as `_default`, is `Yaf_Route_Static` unless a custom default route is configured.

# Parameters

`request`  
The `Yaf_Request_Abstract` instance to route.

# Return Values

Returns `true` if the request has been routed, or `false` if no route matched (e.g. a malformed URI), which makes the dispatcher stop.

# Examples

<div class="example">

<div class="title">

Yaf_Router::route example

</div>

```
<?php
class Bootstrap extends Yaf_Bootstrap_Abstract
{
    public function _initRoute(Yaf_Dispatcher $dispatcher)
    {
        $router = $dispatcher->getRouter();

        $router->addRoute("rewrite", new Yaf_Route_Rewrite(
            "/product/:id",
            ["controller" => "product", "action" => "detail"]
        ));

        /* route a hand-built request, e.g. in a unit test */
        $request = new Yaf_Request_Simple("CLI", null, "index.php",
            "/product/123", null);

        if ($router->route($request)) {
            var_dump($router->getCurrentRoute());
            var_dump($request->getControllerName());
            var_dump($request->getActionName());
            var_dump($request->getParam("id"));
        } else {
            /* no route matched */
        }
    }
}
?>

   
```

    string(7) "rewrite"
    string(7) "product"
    string(6) "detail"
    string(3) "123"

       

</div>

# See Also

Yaf_Router::addRoute

Yaf_Router::getCurrentRoute

Yaf_Dispatcher::dispatch
