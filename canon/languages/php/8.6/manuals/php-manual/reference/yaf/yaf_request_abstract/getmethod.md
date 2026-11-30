<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/getmethod.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::getMethod

Retrieve the request method

# Description

    string Yaf_Request_Abstract::getMethod()

Retrieve the request method

# Parameters

# Return Values

The request method as a string, e.g. GET, POST, PUT, DELETE.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::getMethod example

</div>

```
<?php
class OrderController extends Yaf_Controller_Abstract
{
    public function saveAction()
    {
        $request = $this->getRequest();

        // Assuming the request was sent with POST /order/save
        var_dump($request->getMethod());
    }
}
?>
   
```

    string(4) "POST"

       

</div>

# See Also

Yaf_Request_Abstract::isGet

Yaf_Request_Abstract::isPost

Yaf_Request_Abstract::isPut

Yaf_Request_Abstract::isHead

Yaf_Request_Abstract::isOptions

Yaf_Request_Abstract::isDelete

Yaf_Request_Abstract::isPatch

Yaf_Request_Abstract::isCli

Yaf_Request_Abstract::isXmlHttpRequest
