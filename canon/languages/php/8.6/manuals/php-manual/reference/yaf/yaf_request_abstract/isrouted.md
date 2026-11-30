<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/isrouted.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::isRouted

Determine if the request has been routed

# Description

    bool Yaf_Request_Abstract::isRouted()

Determine whether the request has been routed.

# Parameters

# Return Values

Returns `true` if the request has been routed, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::isRouted example

</div>

```
<?php
class ApiRouter extends Yaf_Route_Interface
{
    public function route(Yaf_Request_Abstract $request)
    {
        // Skip if another router already routed this request
        if ($request->isRouted()) {
            return false;
        }

        if (0 === strpos($request->getRequestUri(), "/api/")) {
            $request->setControllerName("Api")
                    ->setActionName("handle");
            return true;
        }

        return false;
    }

    public function assemble(array $info, array $query = null) {}
}
?>
   
```

</div>

# See Also

Yaf_Router::route

Yaf_Request_Abstract::setRouted
