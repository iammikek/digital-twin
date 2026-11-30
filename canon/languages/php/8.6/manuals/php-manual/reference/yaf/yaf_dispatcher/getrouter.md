<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_dispatcher/getrouter.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Dispatcher::getRouter

Retrieve router instance

# Description

    Yaf_Router Yaf_Dispatcher::getRouter()

Retrieve the `Yaf_Router` instance used by the dispatcher to route requests.

# Parameters

# Return Values

The `Yaf_Router` instance, or `null` if the application is not initialized.

# Examples

<div class="example">

<div class="title">

Yaf_Dispatcher::getRouter example

</div>

```
<?php
class Bootstrap extends Yaf_Bootstrap_Abstract
{
    public function _initRoute(Yaf_Dispatcher $dispatcher)
    {
        $router = $dispatcher->getRouter();

        // Route /product/42 to ProductController::detailAction
        $router->addRoute("product", new Yaf_Route_Rewrite(
            "product/:id",
            array("controller" => "product", "action" => "detail")
        ));
    }
}
?>

   
```

</div>

# See Also

`Yaf_Router`
