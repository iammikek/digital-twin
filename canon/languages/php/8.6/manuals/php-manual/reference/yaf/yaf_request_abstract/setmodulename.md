<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/setmodulename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::setModuleName

Set module name

# Description

    Yaf_Request_Abstract Yaf_Request_Abstract::setModuleName(string $module, [bool $format_name = true])

set module name to request, this is usually used by custom router to set route result module name.

# Parameters

`module`  
`string` module name, it should be in camel style, like "Index" or "Foo_Bar"

`format_name`  
this is introduced in Yaf 3.2.0, by default Yaf will format the name into camel mode, if this is set to `false` , Yaf will set the original name to request.

# Return Values

Returns the request object itself on success, or `null` on failure.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::setModuleName example

</div>

```
<?php
class AdminRouter extends Yaf_Route_Interface
{
    public function route(Yaf_Request_Abstract $request)
    {
        // Serve everything under /admin from the Admin module
        if (0 === strpos($request->getRequestUri(), "/admin")) {
            $request->setModuleName("Admin")
                    ->setControllerName("Dashboard")
                    ->setActionName("index");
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

Yaf_Request_Abstract::setActionName

Yaf_Request_Abstract::getModuleName
