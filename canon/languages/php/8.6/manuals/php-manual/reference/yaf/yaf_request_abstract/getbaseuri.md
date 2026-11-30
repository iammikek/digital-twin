<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/getbaseuri.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::getBaseUri

Retrieve the base URI

# Description

    string Yaf_Request_Abstract::getBaseUri()

Retrieve the base URI

# Parameters

# Return Values

The base URI, or an empty string if not set.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::getBaseUri example

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        $request = $this->getRequest();

        // Assuming the application is served under /myapp,
        // and the request is /myapp/product/view
        var_dump($request->getBaseUri());
        var_dump($request->getRequestUri());
    }
}
?>
   
```

    string(6) "/myapp"
    string(19) "/myapp/product/view"

       

</div>

# See Also

Yaf_Request_Abstract::setBaseUri

Yaf_Request_Abstract::getRequestUri

Yaf_Request_Abstract::setRequestUri
