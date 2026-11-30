<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/getrequesturi.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::getRequestUri

Retrieve the request URI

# Description

    string Yaf_Request_Abstract::getRequestUri()

Retrieve the request URI

# Parameters

# Return Values

The request URI, or an empty string if not set.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::getRequestUri example

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        // Assuming the request is /product/view/id/17
        var_dump($this->getRequest()->getRequestUri());
    }
}
?>
   
```

    string(19) "/product/view/id/17"

       

</div>

# See Also

Yaf_Request_Abstract::setRequestUri

Yaf_Request_Abstract::getBaseUri

Yaf_Request_Abstract::setBaseUri
