<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/getcontrollername.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::getControllerName

Retrieve the controller name

# Description

    string Yaf_Request_Abstract::getControllerName()

Retrieve the controller name

# Parameters

# Return Values

The controller name, or `null` if not set.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::getControllerName example

</div>

```
<?php
class ProductController extends Yaf_Controller_Abstract
{
    public function viewAction()
    {
        // Assuming the request is /product/view/id/17
        var_dump($this->getRequest()->getControllerName());
    }
}
?>
   
```

    string(7) "Product"

       

</div>

# See Also

Yaf_Request_Abstract::getModuleName

Yaf_Request_Abstract::getControllerName

Yaf_Request_Abstract::getActionName

Yaf_Request_Abstract::setModuleName

Yaf_Request_Abstract::setControllerName

Yaf_Request_Abstract::setActionName
