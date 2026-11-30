<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/setrouted.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::setRouted

Mark the request as routed

# Description

    Yaf_Request_Abstract Yaf_Request_Abstract::setRouted([bool $flag = true])

Mark the request as routed

This is called by the router once routing has succeeded. Calling it manually can prevent custom routers from being run afterwards.

# Parameters

`flag`  
The state to set. Defaults to `true`.

# Return Values

Returns the request object itself.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::setRouted example

</div>

```
<?php
class ApiRouter extends Yaf_Route_Interface
{
    public function route(Yaf_Request_Abstract $request)
    {
        if (0 !== strpos($request->getRequestUri(), "/api/")) {
            return false;
        }

        $request->setControllerName("Api")
                ->setActionName("handle");

        // Prevent routers registered after this one from running
        $request->setRouted();

        return true;
    }

    public function assemble(array $info, array $query = null) {}
}
?>
   
```

</div>

# See Also

Yaf_Request_Abstract::isRouted

Yaf_Router::route
