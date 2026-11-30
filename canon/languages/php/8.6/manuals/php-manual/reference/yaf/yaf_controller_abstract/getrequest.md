<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_controller_abstract/getrequest.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Controller_Abstract::getRequest

Retrieve current request object

# Description

    Yaf_Request_Abstract Yaf_Controller_Abstract::getRequest()

Returns the `Yaf_Request_Abstract` instance associated with this controller.

# Parameters

# Return Values

A `Yaf_Request_Abstract` instance, or `null` if no request is available.

# Examples

<div class="example">

<div class="title">

Yaf_Controller_Abstract::getRequest example

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract
{
    public function indexAction() {
        $request = $this->getRequest();
        var_dump($request->getModuleName());
        var_dump($request->getControllerName());
        var_dump($request->getActionName());
    }
}
?>

   
```

    string(5) "Index"
    string(5) "Index"
    string(5) "index"

       

</div>

# See Also

Yaf_Controller_Abstract::getResponse, `Yaf_Request_Abstract`
