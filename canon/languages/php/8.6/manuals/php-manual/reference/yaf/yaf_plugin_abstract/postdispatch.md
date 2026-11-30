<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_plugin_abstract/postdispatch.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Plugin_Abstract::postDispatch

Hook after each dispatch

# Description

    void Yaf_Plugin_Abstract::postDispatch(Yaf_Request_Abstract $request, Yaf_Response_Abstract $response)

This hook is triggered after each dispatch iteration finishes, i.e. after the action has been executed. Like Yaf_Plugin_Abstract::preDispatch, it may be called more than once per request.

# Parameters

`request`  
The `Yaf_Request_Abstract` instance being dispatched.

`response`  
The `Yaf_Response_Abstract` instance.

# Return Values

No value is returned.

# Examples

<div class="example">

<div class="title">

Yaf_Plugin_Abstract::postDispatch example

</div>

```
<?php
class BenchmarkPlugin extends Yaf_Plugin_Abstract
{
    public function postDispatch(Yaf_Request_Abstract $request, Yaf_Response_Abstract $response)
    {
        /* the action has been executed: append some debug
         * information to the response body */
        $elapsed = microtime(true) - Yaf_Registry::get("request_start");
        $response->appendBody(sprintf(
            "\n<!-- rendered in %.3f seconds -->",
            $elapsed
        ));
    }
}

/* plugins are registered in the bootstrap */
class Bootstrap extends Yaf_Bootstrap_Abstract
{
    public function _initPlugin(Yaf_Dispatcher $dispatcher)
    {
        $dispatcher->registerPlugin(new BenchmarkPlugin());
    }
}
?>

   
```

</div>

# See Also

Yaf_Plugin_Abstract::routerStartup

Yaf_Plugin_Abstract::routerShutdown

Yaf_Plugin_Abstract::dispatchLoopStartup

Yaf_Plugin_Abstract::preDispatch

Yaf_Plugin_Abstract::dispatchLoopShutdown

Yaf_Plugin_Abstract::preResponse
