<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_router/getroute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Router::getRoute

Retrieve a route by name

# Description

    Yaf_Route_Interface Yaf_Router::getRoute(string $name)

Retrieve a route by name, see also Yaf_Router::getCurrentRoute

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

Yaf_Router::getRoute example

</div>

```
<?php
class Bootstrap extends Yaf_Bootstrap_Abstract
{
    public function _initRoutes(Yaf_Dispatcher $dispatcher)
    {
        $router = $dispatcher->getRouter();

        $router->addRoute("rewrite", new Yaf_Route_Rewrite(
            "/product/:id",
            ["controller" => "product", "action" => "detail"]
        ));

        /* check what was registered under a given name */
        var_dump($router->getRoute("rewrite"));

        /* an unknown name returns NULL */
        var_dump($router->getRoute("unknown"));
    }
}
?>

   
```

    object(Yaf_Route_Rewrite)#7 (0) {
    }
    NULL

       

</div>

# See Also

Yaf_Bootstrap_Abstract

Yaf_Plugin_Abstract

Yaf_Router::addRoute

Yaf_Router::getCurrentRoute
