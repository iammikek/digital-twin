<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/setactionname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::setActionName

Set action name

# Description

    Yaf_Request_Abstract Yaf_Request_Abstract::setActionName(string $action, [bool $format_name = true])

set action name to request, this is usually used by custom router to set route result action name.

# Parameters

`action`  
`string`, action name, it should in lower case style, like "index" or "foo_bar"

`format_name`  
this is introduced in Yaf 3.2.0, by default Yaf will format the name into lower case style, if this is set to `false` , Yaf will set the original name to request.

# Return Values

Returns the request object itself on success, or `null` on failure.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::setActionName example

</div>

```
<?php
class RestRouter extends Yaf_Route_Interface
{
    public function route(Yaf_Request_Abstract $request)
    {
        // Route any /api request to ApiController::ordersAction
        if (0 === strpos($request->getRequestUri(), "/api")) {
            $request->setControllerName("Api")
                    ->setActionName("orders");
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

Yaf_Request_Abstract::setControllerName

Yaf_Request_Abstract::setModuleName

Yaf_Request_Abstract::getActionName
