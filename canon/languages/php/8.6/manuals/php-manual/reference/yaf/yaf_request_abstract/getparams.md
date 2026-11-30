<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/getparams.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::getParams

Retrieve all parameters

# Description

    array Yaf_Request_Abstract::getParams()

Retrieves all parameters from the request.

# Parameters

# Return Values

An array of all parameters, or `null` if none are set.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::getParams example

</div>

```
<?php
class ProductController extends Yaf_Controller_Abstract
{
    public function viewAction()
    {
        // Assuming the request is /product/view/id/17/sort/price
        var_dump($this->getRequest()->getParams());
    }
}
?>
   
```

    array(2) {
      ["id"]=>
      string(2) "17"
      ["sort"]=>
      string(5) "price"
    }

       

</div>

# See Also

Yaf_Request_Abstract::setParam

Yaf_Request_Abstract::getParam

Yaf_Request_Abstract::clearParams
