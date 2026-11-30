<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_plugin_abstract/preresponse.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Plugin_Abstract::preResponse

Hook before the response is sent

# Description

    void Yaf_Plugin_Abstract::preResponse(Yaf_Request_Abstract $request, Yaf_Response_Abstract $response)

This hook is intended to be triggered before the response is sent to the client.

> [!WARNING]
> As of this version this hook is never called: it is registered on `Yaf_Plugin_Abstract` but not wired into the dispatch flow. Overriding it has no effect.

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

Yaf_Plugin_Abstract::preResponse example

</div>

```
<?php
class MinifyPlugin extends Yaf_Plugin_Abstract
{
    public function preResponse(Yaf_Request_Abstract $request, Yaf_Response_Abstract $response)
    {
        /* meant to minify the body right before it is sent; note
         * that, as of this version, this hook is never actually
         * called */
        $response->setBody(
            preg_replace("/>\s+</", "><", $response->getBody())
        );
    }
}

/* plugins are registered in the bootstrap */
class Bootstrap extends Yaf_Bootstrap_Abstract
{
    public function _initPlugin(Yaf_Dispatcher $dispatcher)
    {
        $dispatcher->registerPlugin(new MinifyPlugin());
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

Yaf_Plugin_Abstract::postDispatch

Yaf_Plugin_Abstract::dispatchLoopShutdown
