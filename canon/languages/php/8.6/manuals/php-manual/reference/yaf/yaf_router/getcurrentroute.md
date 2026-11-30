<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_router/getcurrentroute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Router::getCurrentRoute

Get the effective route name

# Description

    string Yaf_Router::getCurrentRoute()

Get the name of the route which is effective in the route process.

> [!NOTE]
> You should call this method after the route process finished, since before that, this method will always return `null`.

# Parameters

# Return Values

String, the name of the effective route.

# Examples

<div class="example">

<div class="title">

Register some routes in Bootstrap

</div>

```
<?php
class Bootstrap extends Yaf_Bootstrap_Abstract{
    public function _initConfig() {
        $config = Yaf_Application::app()->getConfig();
        Yaf_Registry::set("config", $config);
    }

    public function _initRoute(Yaf_Dispatcher $dispatcher) {
        $router = $dispatcher->getRouter();
        $rewrite_route  = new Yaf_Route_Rewrite(
            "/product/list/:page",
            array(
                "controller" => "product",
                "action"     => "list",
            )
        ); 

        $regex_route  = new Yaf_Route_Rewrite(
            "#^/product/info/(\d+)",
            array(
                "controller" => "product",
                "action"     => "info",
            )
        ); 
        
        $router->addRoute('rewrite', $rewrite_route)->addRoute('regex', $regex_route);
    } 

    /**
     * register plugin 
     */
    public function __initPlugins(Yaf_Dispatcher $dispatcher) {
        $dispatcher->registerPlugin(new DummyPlugin());
    }
}
?>

   
```

</div>

<div class="example">

<div class="title">

plugin Dummy.php (under [application.directory](#configuration.yaf.directory)/plugins)

</div>

```
<?php
class DummyPlugin extends Yaf_Plugin_Abstract {
    public function routerShutdown(Yaf_Request_Abstract $request, Yaf_Response_Abstract $response) {
         var_dump(Yaf_Dispatcher::getInstance()->getRouter()->getCurrentRoute());
    }
}
?>

   
```

    /* for http://yourdomain.com/product/list/1
     * DummyPlugin will output:
     */
    string(7) "rewrite"

    /* for http://yourdomain.com/product/info/34
     * DummyPlugin will output:
     */
    string(5) "regex"

    /* for other request URI
     * DummyPlugin will output:
     */
    string(8) "_default"

       

</div>

# See Also

Yaf_Bootstrap_Abstract

Yaf_Plugin_Abstract

Yaf_Router::addRoute
