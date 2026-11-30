<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/clearparams.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::clearParams

Remove all parameters

# Description

    Yaf_Request_Abstract Yaf_Request_Abstract::clearParams()

Remove all parameters set by the router, or by Yaf_Request_Abstract::setParam.

# Parameters

# Return Values

Returns the request object itself.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::clearParams example

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        $request = $this->getRequest();

        $request->setParam("referrer", "newsletter");
        var_dump($request->getParam("referrer"));

        $request->clearParams();
        var_dump($request->getParam("referrer"));
    }
}
?>
   
```

    string(10) "newsletter"
    NULL
       

</div>

# See Also

Yaf_Request_Abstract::setParam

Yaf_Request_Abstract::getParam

Yaf_Request_Abstract::getParams
