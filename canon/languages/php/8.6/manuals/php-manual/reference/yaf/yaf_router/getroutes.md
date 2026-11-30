<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_router/getroutes.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Router::getRoutes

Retrieve registered routes

# Description

    mixed Yaf_Router::getRoutes()

Retrieve registered routes

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

Yaf_Router::getRoutes example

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

        /* besides the custom one, the built-in "_default" route is
           also part of the route table */
        var_dump(array_keys($router->getRoutes()));
    }
}
?>

   
```

    array(2) {
      [0]=>
      string(8) "_default"
      [1]=>
      string(7) "rewrite"
    }

       

</div>

# See Also

Yaf_Router::getRoute

Yaf_Router::addRoute

Yaf_Dispatcher::getRouter
